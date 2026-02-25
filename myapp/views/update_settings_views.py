import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from myapp.models.user import User  # 假设你有一个 UserProfile 模型
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.urls import reverse

def update_settings(request):
    if request.method == 'POST':
        try:
            # 解析请求体中的 JSON 数据
            data = json.loads(request.body)
            gender = data.get('gender')
            volume = data.get('volume')
            voice = data.get('voice')
            username = data.get('uname')

            # 获取当前登录用户的账户信息
            account = request.session.get('account')  # 假设你已经在 session 中存储了用户的 account

            if not account:
                return JsonResponse({'success': False, 'message': '用户未登录'}, status=401)

            # 查询用户
            user = User.objects.get(account=account)

            should_logout = False

            # 更新用户的设置
            if gender is not None and user.sex != gender:
                user.sex = gender
                user.save()
                should_logout = True

            # 更新用户名
            if username and user.uname != username:
                user.uname = username
                user.save()
                should_logout = True

            request.session['voice_speed'] = voice
            request.session['volume'] = volume

            # 如果需要退出登录，则执行logout操作
            if should_logout:
                logout(request)  # 清除用户的session信息

                # 返回一个重定向响应到登出后的URL
                logout_url = reverse('logout')  # 假设你有一个名为'logout'的URL名称
                return JsonResponse({
                    'success': True,
                    'message': '设置已成功保存！请重新登录。',
                    'redirect': logout_url
                }, status=200)

            # 返回成功响应
            return JsonResponse({'success': True, 'message': '设置已成功保存！'})
        except User.DoesNotExist:
            return JsonResponse({'success': False, 'message': '用户不存在'}, status=404)
        except Exception as e:
            # 处理其他异常情况
            return JsonResponse({'success': False, 'message': str(e)}, status=400)

    # 如果请求方法不是 POST，返回错误响应
    return JsonResponse({'success': False, 'message': '无效的请求方法'}, status=405)