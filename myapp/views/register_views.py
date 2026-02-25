import json

from django.http import JsonResponse

from myapp.models import User
from myapp.models.forms import RegistrationForm


def generate_next_id():
    # 查询数据库中已有的 id
    existing_ids = User.objects.values_list('id', flat=True)
    existing_numbers = [int(id.lstrip('0')) for id in existing_ids]

    # 找到下一个可用的编号
    if not existing_numbers:
        next_number = 1
    else:
        next_number = max(existing_numbers) + 1

    # 格式化为三位数的字符串
    return f"{next_number:03d}"

def register_api(request):
    if request.method == 'POST':
        data = json.loads(request.body.decode('utf-8'))

        form = RegistrationForm(data)
        if form.is_valid():
            user = form.save(commit=False)
            user.id = generate_next_id()  # 生成新的 id
            user.pwd = form.cleaned_data['password']
            user.status = 1
            user.save()
            return JsonResponse({'status': True, 'message': '注册成功'})
        else:
            return JsonResponse({'status': False, 'message': form.errors.as_json()})
    return JsonResponse({'status': False, 'message': '无效的请求方法'})