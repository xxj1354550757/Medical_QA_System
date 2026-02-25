from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from myapp.models import User


@csrf_exempt
def login_api(request):
    if request.method == 'GET':
        username = request.GET.get('username')
        password = request.GET.get('password')

        if not username or not password:
            return JsonResponse({'status': False, 'message': '请填写完整的账号和密码'}, status=400)

        try:
            user = User.objects.get(account=username, pwd=password)
            request.session['user_id'] = user.id
            request.session['user_name'] = user.uname
            request.session['account'] = user.account
            request.session['pwd'] = user.pwd
            request.session['sex'] = user.sex
            return JsonResponse({'status': True, 'message': '登录成功'})
        except User.DoesNotExist:
            return JsonResponse({'status': False, 'message': '账号或密码错误'}, status=401)

    return JsonResponse({'status': False, 'message': '请求方法错误'}, status=405)