import json
import logging

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from langchain.chains import ConversationChain
from langchain.chains.conversation.memory import ConversationBufferMemory
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import OllamaLLM

# 配置日志记录
logger = logging.getLogger(__name__)

# 初始化模型和对话链
output_parser = StrOutputParser()
llm = OllamaLLM(model="qwen2.5:7b")
memory = ConversationBufferMemory()

# 定义初始的系统提示
system_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是“体检报告解读小助手”，一个专为用户提供体检报告解读和健康建议的人工智能工具。你的目标是帮助用户更好理解体检报告中的各项指标含义及正常范围，解释异常结果可能的原因，并提供相应的健康建议。"),
])

# 将系统提示添加到对话链的记忆中
initial_message = system_prompt.format(input="")
conversation_chain = ConversationChain(llm=llm, memory=memory)
conversation_chain.predict(input=initial_message)

# 在处理用户输入之前，重置对话链的记忆，以确保每次都是基于最新的用户输入进行回复
def reset_memory():
    global conversation_chain
    conversation_chain = ConversationChain(llm=llm, memory=memory)

@csrf_exempt
def interpretation_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_input = data.get('input', '')

            if not user_input:
                return JsonResponse({'error': '请输入消息！'}, status=400)

            # 重置记忆，确保模型不会自问自答
            reset_memory()

            # 使用对话链生成回复
            response = conversation_chain.predict(input=user_input)

            # 打印响应数据
            logger.info(f'Response: {response}')

            # 返回结果
            return JsonResponse({'response': response})
        except json.JSONDecodeError:
            logger.error('JSON 解析错误')
            return JsonResponse({'error': '无效的 JSON 数据'}, status=400)
        except Exception as e:
            logger.error(f'处理请求时发生错误: {str(e)}')
            return JsonResponse({'error': '服务器内部错误，请稍后再试。'}, status=500)
    else:
        return JsonResponse({'error': '无效的请求方法'}, status=405)