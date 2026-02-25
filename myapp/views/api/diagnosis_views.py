import json
import logging
from typing import Dict, Any

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from langchain.chains import ConversationChain
from langchain.memory import ConversationSummaryMemory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_ollama import OllamaLLM
from langchain.chains.conversation.base import ConversationChain


# 配置日志记录
logger = logging.getLogger(__name__)

# 高级医疗诊断系统提示
MEDICAL_SYSTEM_PROMPT = """
你是一名经验丰富的全科医生，拥有以下专业特点：
1. 具备系统性思维和严谨的诊断方法
2. 善于通过结构化的问诊获取关键病情信息
3. 能够根据患者症状进行初步分析和风险评估
4. 提供专业、同理心且易于理解的医疗建议

诊断流程:
- 询问收集用户症状信息
- 分析症状的可能原因
- 给出初步诊断建议和后续建议

注意事项:
- 始终保持专业、同情和耐心的态度
- 始终使用中文进行回答
- 使用清晰、通俗易懂的医学语言
- 尊重患者隐私,保持谨慎和专业
"""

def create_medical_chain():
    """创建医疗诊断对话链"""
    # 选择更强大的模型
    llm = OllamaLLM(model="qwen2.5:1.5b")  # 建议使用更大参数的模型

    # 使用摘要记忆,更好地保留对话上下文
    memory = ConversationSummaryMemory(
        llm=llm,
        max_token_limit=500,  # 控制记忆长度
        return_messages=True
    )

    # 构建更复杂的提示模板
    prompt = ChatPromptTemplate.from_messages([
        ("system", MEDICAL_SYSTEM_PROMPT),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}")
    ])

    # 创建对话链
    conversation_chain = ConversationChain(
        llm=llm,
        memory=memory,
        prompt=prompt,
        verbose=True  # 开启详细日志
    )

    return conversation_chain

# 全局对话链
medical_chain = create_medical_chain()

@csrf_exempt
def diagnosis_view(request):
    """医疗诊断视图"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_input = data.get('input', '')

            if not user_input:
                return JsonResponse({'error': '请输入症状描述'}, status=400)

            # 使用对话链生成回复
            response = medical_chain.predict(input=user_input)

            # 记录和返回
            logger.info(f'诊断交互: {user_input} -> {response}')
            return JsonResponse({
                'response': response,
                'status': '初步诊断中'
            })

        except json.JSONDecodeError:
            logger.error('JSON解析错误')
            return JsonResponse({'error': '无效的数据格式'}, status=400)
        except Exception as e:
            logger.error(f'诊断过程错误: {str(e)}')
            return JsonResponse({'error': '诊断服务异常'}, status=500)
    else:
        return JsonResponse({'error': '仅支持POST请求'}, status=405)