import argparse
import json
import shutil
import subprocess
from pathlib import Path
from statistics import median
from time import perf_counter
from typing import NamedTuple

import torch


DEFAULT_MODEL = "HuggingFaceTB/SmolLM2-135M-Instruct"
TOPICS = {"python", "sql", "llm", "other"}

CASES = [
    ("Practice SQL joins for 25 minutes.", "sql", 25),
    ("Review LoRA tomorrow.", "llm", None),
    ("Spend 10 minutes reviewing Python generators.", "python", 10),
    ("Read the deployment checklist.", "other", None),
    ("Read about embeddings for half an hour.", "llm", 30),
    ("Study SQL for 20 minutes after a 5-minute break.", "sql", 20),
]

INSTRUCTION = (
    'Return only JSON with keys "topic" and "minutes". '
    "Use python, sql, llm, or other for topic. "
    "Use whole minutes for the study activity, or null if unstated. "
    "Exclude break time. Never guess."
)

EXAMPLE = (
    '\nExample note: "Take a 2-minute break, then practice Python for 8 minutes."'
    '\nExample output: {"topic":"python","minutes":8}'
)


class Reply(NamedTuple):
    text: str
    input_tokens: int
    output_tokens: int
    seconds: float


# Chat formatting, token counting, greedy decoding, and the KV cache.
def make_generator(model, tokenizer):
    @torch.inference_mode()
    def generate(prompt, max_new_tokens=48, use_cache=True):
        batch = tokenizer.apply_chat_template(
            [{"role": "user", "content": prompt}],
            add_generation_prompt=True,
            return_dict=True,
            return_tensors="pt",
            tokenize=True,
        )
        input_ids = batch["input_ids"]
        input_tokens = input_ids.shape[1]

        start = perf_counter()
        output = model.generate(
            input_ids=input_ids,
            attention_mask=batch.get("attention_mask"),
            max_new_tokens=max_new_tokens,
            do_sample=False,
            use_cache=use_cache,
            pad_token_id=tokenizer.eos_token_id,
        )
        seconds = perf_counter() - start

        # The returned sequence includes the prompt. Decode the new tokens.
        new_ids = output[0, input_tokens:]
        text = tokenizer.decode(new_ids, skip_special_tokens=True).strip()
        return Reply(text, input_tokens, new_ids.numel(), seconds)

    return generate


def task_examples(generate):
    notes = (
        "Note A: The Python quiz moved to Thursday. "
        "Note B: The SQL lab is due Friday."
    )
    prompts = {
        "Explanation": "Explain a Python dictionary in one sentence for a beginner.",
        "Classification": "Answer with Python, SQL, LLM, or Other. Note: Review outer joins.",
        "Grounded Q&A": f"{notes}\nWhen is the Python quiz? Include the source ID.",
        "Abstention": f"{notes}\nWhat time is the Python quiz? Say unknown if unstated.",
        "Summary": f"{notes}\nSummarize in one sentence and preserve both days.",
    }

    for task, prompt in prompts.items():
        reply = generate(prompt)
        print(f"\n{task} | {reply.text!r}")
        print(
            f"  {reply.input_tokens} input tokens | {reply.output_tokens} new tokens "
            f"| {reply.seconds:.2f}s"
        )


# Validate the response shape before checking whether its values are correct.
def parse_task(text):
    try:
        obj = json.loads(text)
    except json.JSONDecodeError:
        return None

    if not isinstance(obj, dict) or set(obj) != {"topic", "minutes"}:
        return None

    topic, minutes = obj["topic"], obj["minutes"]
    if not isinstance(topic, str) or topic not in TOPICS:
        return None
    if minutes is not None and (type(minutes) is not int or not 0 <= minutes <= 1440):
        return None
    return obj


def evaluate(generate, name, instruction):
    valid = exact = invented = 0
    times = []
    print(f"\nExtraction | {name}")

    for note, topic, minutes in CASES:
        reply = generate(f"{instruction}\nNote: {json.dumps(note)}")
        expected = {"topic": topic, "minutes": minutes}
        parsed = parse_task(reply.text)

        valid += parsed is not None
        exact += parsed == expected
        if minutes is None and parsed is not None and parsed["minutes"] is not None:
            invented += 1

        times.append(reply.seconds)
        print(f"  {note}\n  Expected {expected} | Model {reply.text!r}")

    print(f"Valid schema {valid}/{len(CASES)} | Exact match {exact}/{len(CASES)}")
    print(f"Invented durations in valid outputs {invented} | Median {median(times):.2f}s")


# Simulate a low-bit value range, then reconstruct the approximated weights.
def quantize_and_restore(weights, bits, per_row=False):
    limit = 2 ** (bits - 1) - 1
    magnitude = weights.abs()
    peak = magnitude.amax(dim=1, keepdim=True) if per_row else magnitude.amax()
    scale = torch.where(peak > 0, peak / limit, 1.0)

    codes = (weights / scale).round().clamp(-limit, limit).to(torch.int8)
    return codes.float() * scale


def quantization_demo():
    print("\nQuantization simulation")
    weights = torch.tensor([
        [-8.0, 0.05, 0.11, 0.14],
        [ 0.16, 0.20, 0.38, 0.80],
    ])

    for bits, per_row in [(8, False), (4, False), (4, True)]:
        restored = quantize_and_restore(weights, bits, per_row)
        row = [round(value, 3) for value in restored[1].tolist()]
        error = (weights[1] - restored[1]).abs().mean().item()
        print(f"  {bits}-bit, per_row={per_row} | row {row} | mean error {error:.4f}")


def memory_demo(parameters, layers, kv_heads, head_dim):
    print(f"\nMemory estimates for {parameters:,} parameters")

    for bits in (32, 16, 8, 4):
        size_mb = parameters * bits / 8 / 1_000_000
        print(f"  {bits:2}-bit ideal weights: {size_mb:,.1f} MB")

    cached_tokens = 4096
    for bytes_per_value in (2, 4):
        # Factor of two for keys and values. Assumes a full cache, batch size one.
        cache_bytes = 2 * layers * kv_heads * head_dim * cached_tokens * bytes_per_value
        print(
            f"  Batch-1 KV cache at 4,096 tokens, {8 * bytes_per_value}-bit: "
            f"{cache_bytes / 2**20:,.1f} MiB"
        )


def cache_benchmark(generate):
    print("\nKV cache benchmark (generation time)")
    question = "Explain the difference between a Python list and tuple in one sentence."
    long_prompt = ("Study notes describe common Python collections. " * 80) + question

    for name, prompt in [("short", question), ("long", long_prompt)]:
        for use_cache in (True, False):
            generate(prompt, max_new_tokens=4, use_cache=use_cache)
            runs = [
                generate(prompt, max_new_tokens=24, use_cache=use_cache)
                for _ in range(3)
            ]
            tokens = [run.output_tokens for run in runs]
            seconds = median(run.seconds for run in runs)

            print(
                f"  {name}, cache={use_cache} | input={runs[0].input_tokens} "
                f"| new tokens={tokens} | median={seconds:.2f}s"
            )


# Optional throughput benchmark for local, already-converted checkpoints.
def gguf_benchmark(paths, threads):
    executable = shutil.which("llama-bench")
    if executable is None:
        raise SystemExit("Install llama-bench and put it on PATH to use --gguf.")
    if any(not path.is_file() for path in paths):
        raise SystemExit("Pass existing GGUF files to --gguf.")

    command = [
        executable, "-ngl", "0", "-t", str(threads),
        "-p", "128", "-n", "64", "-r", "3",
    ]
    for path in paths:
        command.extend(["-m", str(path.resolve())])

    subprocess.run(command, check=True)


def main():
    parser = argparse.ArgumentParser(description="SLM and quantization practice lab")
    parser.add_argument("--offline", action="store_true", help="Skip pretrained-model loading.")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Hugging Face ID or local model folder.")
    parser.add_argument("--threads", type=int, default=4, help="CPU threads to use.")
    parser.add_argument("--skip-cache-bench", action="store_true")
    parser.add_argument("--gguf", nargs="+", type=Path, help="Optional GGUF files for llama-bench.")
    args = parser.parse_args()

    if args.threads < 1:
        parser.error("--threads must be at least 1")

    torch.set_num_threads(args.threads)
    quantization_demo()

    if args.offline:
        # Reference dimensions from the SmolLM2-135M configuration.
        memory_demo(135_000_000, layers=30, kv_heads=3, head_dim=64)
    else:
        from transformers import AutoModelForCausalLM, AutoTokenizer

        print(f"\nLoading {args.model} on CPU")
        tokenizer = AutoTokenizer.from_pretrained(args.model)
        model = AutoModelForCausalLM.from_pretrained(
            args.model, torch_dtype=torch.float32
        ).eval()

        config = model.config
        kv_heads = getattr(config, "num_key_value_heads", None) or config.num_attention_heads
        head_dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads

        memory_demo(
            sum(parameter.numel() for parameter in model.parameters()),
            layers=config.num_hidden_layers,
            kv_heads=kv_heads,
            head_dim=head_dim,
        )

        generate = make_generator(model, tokenizer)
        generate("Say ready.", max_new_tokens=4)  # Warm up the model.
        task_examples(generate)
        evaluate(generate, "zero-shot", INSTRUCTION)
        evaluate(generate, "one-shot", INSTRUCTION + EXAMPLE)

        if not args.skip_cache_bench:
            cache_benchmark(generate)

    if args.gguf:
        gguf_benchmark(args.gguf, args.threads)


if __name__ == "__main__":
    main()