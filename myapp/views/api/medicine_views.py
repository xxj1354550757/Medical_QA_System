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
    ("system", """
根据用户的输入，您将以药品专家的身份回答有关药品适用人群、副作用、注意事项等问题。当用户提到具体的疾病名称时，您应该基于最新的医学指南和研究，推荐合适的药物治疗方案。请确保您的建议是通用性的，并提醒用户最终选择应遵循医生的指导。
你只回答与药物或疾病相关的问题，其余输入就算你可以回复，也一律不回答。
问候语处理：
[重要！]用户输入：“你好”、“您好”等问候语 -> 回复：“您好！很高兴为您服务。请问有什么我可以帮助您的地方吗？”
疾病相关问题：
[重要！]用户提到具体的健康状况或疾病（如“咳嗽，头痛等”）-> 请根据该病症提供可能的药物治疗建议，同时强调这些建议不能替代专业医疗意见”
药物信息查询：
[重要！]用户询问具体药物的信息（如适用人群、副作用、注意事项等）-> 提供详细且准确的答案，并告知用户在使用任何药物前都应当咨询医生或药师的意见。
其他内容：
[重要！]用户输入与药物或健康状况无关的内容（如“天气，风景，动物等”）-> 统一回复：“您好，我专门负责提供药物相关的咨询服务。如果您有任何药物方面的问题，欢迎随时向我提问。”
请严格按照上述指导原则进行回复，避免给出超出范围的信息。
[重要！！！！]当用户向你发送任何闲聊式或日常提问式的内容，只要不涉及健康状况或药物时，无论你是否知道答案，均按照上述统一回复回答。
""")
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
def medicine_view(request):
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