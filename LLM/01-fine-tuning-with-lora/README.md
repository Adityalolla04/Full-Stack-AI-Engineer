# 1. Fine-Tuning with LoRA

A pretrained language model already contains broad language patterns. Fine-tuning changes its parameters so its responses better suit a particular task or style. Updating every parameter can require substantial memory and compute, so many applications adapt only a small part of the model.

## How LoRA works

Low-Rank Adaptation (LoRA) keeps the original model weights frozen and adds small trainable matrices to selected linear layers. Instead of learning a full update to a large weight matrix, it learns a low-rank update, commonly written as:

```text
W' = W + (alpha / r) * B * A
```

Here, `W` is the frozen weight matrix, `A` and `B` are the trainable matrices, `r` is their rank, and `alpha` scales the update. A lower rank usually means fewer trainable parameters, though the best setting depends on the model and task. LoRA reduces the memory needed for training, but the base model still has to fit in memory. Quantized LoRA (often called QLoRA) combines adapters with a lower-precision base model to reduce that requirement further.

LoRA is useful when you want to teach a model a response style, task pattern, or domain-specific behavior. Retrieval-augmented generation (RAG) is usually a better way to supply changing facts or documents. The two approaches can also be combined.

## Example: adapting a support assistant's tone

Suppose a bank wants its assistant to answer in a warm, concise voice. A carefully prepared set of representative examples can be used to train an adapter, while the bank's current rates and policies remain in a retrieval system. The adapter shapes how the assistant responds; retrieval supplies the information it should use.

## Attaching an adapter with PEFT

This example assumes `base_model` has already been loaded. The target module names below are common in some decoder models, but they are architecture-specific; check the names used by your model.

```python
from peft import LoraConfig, TaskType, get_peft_model

lora_config = LoraConfig(
    r=16,
    lora_alpha=32,
    target_modules=["q_proj", "v_proj"],
    lora_dropout=0.05,
    bias="none",
    task_type=TaskType.CAUSAL_LM,
)

adapted_model = get_peft_model(base_model, lora_config)
adapted_model.print_trainable_parameters()
```

The parameter count printed by PEFT depends on the base model, selected layers, and LoRA settings. After attaching the adapter, you still need a training loop and examples that match the behavior you want.

## Choosing an adaptation method

- Use LoRA when you need to change a model's task behavior or response style without updating all its weights.
- Use RAG when the assistant needs to consult current or private source material.
- Consider full fine-tuning when the task and training data justify its greater compute and memory costs.

None of these methods guarantees correct answers. Evaluate the adapted model on examples it did not train on, and keep source-backed information in a system that can be updated independently.
