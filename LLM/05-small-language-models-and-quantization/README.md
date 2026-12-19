# 5. Small Language Models and Quantization

Small language models (SLMs) have fewer parameters than the largest general-purpose models, but there is no single parameter-count cutoff that defines an SLM. Their usefulness depends on the task, training, hardware, and comparison model. A smaller model can be faster, cheaper, or easier to run locally, while a larger model may handle more difficult tasks.

## What quantization changes

Model weights are stored as numbers. Quantization represents those numbers with fewer bits, reducing the space needed for the weights and sometimes improving inference speed. For example, a 4-bit representation uses fewer bits per weight than a 16-bit representation. The exact memory savings depend on metadata, runtime, and hardware; activations and the key-value cache also take memory. Lower precision can reduce quality, so the trade-off should be measured on the tasks that matter.

Post-training quantization applies after a model has been trained. Quantization-aware training instead accounts for lower-precision behavior during training. GGUF is a model-file format commonly used with the `llama.cpp` ecosystem; it is not a universal format for every inference engine.

Running a model locally can keep document processing on a device, but local execution alone does not guarantee privacy. Consider where logs, caches, and application data are stored as well.

## Loading a 4-bit model with Transformers

This example uses a gated model repository. Use a model you are authorized to download, and check that your hardware and installed versions of PyTorch, Transformers, and bitsandbytes support 4-bit loading.

```python
import torch
from transformers import AutoModelForCausalLM, BitsAndBytesConfig

quantization_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_compute_dtype=torch.float16,
)

model = AutoModelForCausalLM.from_pretrained(
    "meta-llama/Meta-Llama-3-8B-Instruct",
    quantization_config=quantization_config,
    device_map="auto",
)
```

Quantization is an implementation choice, not a guarantee that a model will fit or retain its original quality. Benchmark memory use and answer quality in the environment where the model will run.
