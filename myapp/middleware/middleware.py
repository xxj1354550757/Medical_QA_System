from django.shortcuts import redirect
from django.urls import reverse
from django.utils.deprecation import MiddlewareMixin

class LoginRequiredMiddleware(MiddlewareMixin):
    def process_request(self, request):
        # 允许访问的 URL 列表
        allowed_urls = [
            reverse('login'),  # 登录页面
            reverse('login_api'),  # 登录 API
            reverse('register'),  # 注册页面
            reverse('register_api'),  # 登录 API
        ]

        # 检查用户是否登录
        if 'user_id' not in request.session and request.path not in allowed_urls:
            return redirect('login')