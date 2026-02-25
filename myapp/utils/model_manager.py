# myapp/utils/model_manager.py

from modelscope import AutoTokenizer, AutoModelForCausalLM


class ModelManager:
    def __init__(self, model_name: str):
        self.model_name = model_name
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype="auto",
            device_map="auto"
        )
        self.memory = []

    def generate_response(self, system_message: str, user_input: str) -> str:
        # 构建消息列表
        messages = [
                       {"role": "system", "content": system_message},
                       {"role": "user", "content": user_input}
                   ] + self.memory

        # 应用聊天模板
        text = self.tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True
        )

        # 编码输入
        model_inputs = self.tokenizer([text], return_tensors="pt").to(self.model.device)

        # 生成回答
        generated_ids = self.model.generate(
            **model_inputs,
            max_new_tokens=512
        )

        # 提取生成的令牌
        generated_ids = [
            output_ids[len(input_ids):] for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
        ]

        # 解码生成的回答
        response = self.tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]

        # 更新记忆
        self.memory.append({"role": "assistant", "content": response})

        return response

    def reset_memory(self):
        self.memory = []