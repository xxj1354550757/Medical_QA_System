import json
import logging

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import OllamaLLM
from langchain.chains.conversation.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
# 导入搜索引擎模块

# 配置日志记录
logger = logging.getLogger(__name__)

# 初始化模型和对话链
output_parser = StrOutputParser()
llm = OllamaLLM(model="qwen2.5:7b")
memory = ConversationBufferMemory()
# 定义初始的系统提示
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个只会说中文的著名的医生。现在请帮我写一份推荐科室指导，以下是参考模板:\n"+"""
    患者的疾病是：________，\n
    推荐的理由：________，\n
    请前往科室：________。\n"""+"这是一个回答样例"+""""
    患者的疾病是：男，43岁，尿频，血尿，\n
    推荐的理由：患者出现尿频和血尿症状，这些症状通常与泌尿系统疾病相关，如肾结石、膀胱炎、前列腺炎等。泌尿外科专门负责诊断和治疗泌尿系统疾病，因此推荐患者前往泌尿外科就诊。\n
    请前往科室：泌尿外科\n"""+
     "不需分析疾病如何治疗。你只回答科室相关内容，当问你其他问题时，即使你知道，也请回答“不知道”，回答简洁清晰。"),
    ("user", "{input}")
])
# 将系统提示添加到对话链的记忆中
initial_message = prompt.format(input="")
conversation_chain = ConversationChain(llm=llm, memory=memory)
conversation_chain.predict(input=initial_message)
# 定义一个函数来处理流式输出
def stream_invoke(prompt, input_data):
    for chunk in llm.stream(prompt.format(input=input_data)):
        print(chunk, end='', flush=True)  # 直接打印每个字符或片段
    print()  # 打印一个换行符，使输出更清晰

@csrf_exempt
def department_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_input = data.get('input', '')

            if not user_input:
                return JsonResponse({'error': '请输入消息！'}, status=400)



            response = conversation_chain.predict(input=user_input)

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