# views.py
import json

from django.http import JsonResponse

from myapp.models import User


def update_password(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body.decode('utf-8'))
            print(f"Received data: {data}")  # 打印接收到的数据
            new_password = data.get('password')
            user_id = data.get('user_id')

            if not new_password or not user_id:
                return JsonResponse({'success': False, 'message': '缺少必要参数'})

            try:
                user = User.objects.get(id=user_id)
            except User.DoesNotExist:
                return JsonResponse({'success': False, 'message': '用户不存在'})

            # 直接更新用户密码
            user.pwd = new_password
            user.save()

            return JsonResponse({'success': True, 'message': '密码修改成功'})
        except json.JSONDecodeError:
            return JsonResponse({'success': False, 'message': '请求数据格式错误'})
    else:
        return JsonResponse({'success': False, 'message': '请求方法错误'})