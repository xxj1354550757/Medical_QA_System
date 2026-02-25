from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def get_session_data(request):
    if request.method == 'GET':
        # 获取当前登录用户的账户信息
        account = request.session.get('account')  # 假设你已经在 session 中存储了用户的 account

        if not account:
            return JsonResponse({'success': False, 'message': '用户未登录'}, status=401)

        # 从会话中获取语速设置和语言设置
        voice_speed = request.session.get('voice_speed', 'normal')
        volume = request.session.get('volume', 'normal')

        # 返回会话数据
        return JsonResponse({'success': True, 'voice_speed': voice_speed, 'volume': volume})

    # 如果请求方法不是 GET，返回错误响应
    return JsonResponse({'success': False, 'message': '无效的请求方法'}, status=405)