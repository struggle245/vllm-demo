from vllm import LLM, SamplingParams

# 1. 加载模型 (以 TinyLlama 为例，模型小，适合快速上手)
# 你可以把这里的模型路径换成自己的，比如 "meta-llama/Llama-2-7b-hf"
llm = LLM(model="TinyLlama/TinyLlama-1.1B-Chat-v0.4")

# 2. 配置生成参数
sampling_params = SamplingParams(
    temperature=0.7,   # 控制随机性，越低越确定
    max_tokens=100,    # 最大生成长度
    top_p=0.9
)

# 3. 准备输入并执行推理
prompts = [
    "Explain AI in simple terms:",
    "What is the capital of France?",
]
outputs = llm.generate(prompts, sampling_params)

# 4. 打印结果
for output in outputs:
    prompt = output.prompt
    generated_text = output.outputs[0].text
    print(f"Prompt: {prompt!r}, Generated: {generated_text!r}")