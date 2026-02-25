from django.shortcuts import render

def index(request):
    user_name = request.session.get('user_name', '未设置用户')
    return render(request, 'MainContainer.html', {'user_name': user_name})

def doctor(request):
    user_name = request.session.get('user_name', '未设置用户')
    return render(request, 'Doctor.html', {'user_name': user_name})
def setting(request):
    user_id = request.session.get('user_id', '无')
    user_name = request.session.get('user_name', '未设置用户')
    account = request.session.get('account', '无')
    pwd = request.session.get('pwd', '无')
    sex = request.session.get('sex', '无')
    context = {
        'user_id': user_id,
        'user_name': user_name,
        'account': account,
        'pwd': pwd,
        'sex': sex
    }
    return render(request, 'Systemsettings.html', context)

def department(request):
    user_name = request.session.get('user_name', '未设置用户')
    return render(request, 'DepartmentGuidance.html', {'user_name': user_name})

def login(request):
    return render(request, "login.html")
def register(request):
    return render(request, "register.html")

def assistant(request):
    user_name = request.session.get('user_name', '未设置用户')
    return render(request, 'InterpretationAssistant.html', {'user_name': user_name})

def medicine(request):
    user_name = request.session.get('user_name', '未设置用户')
    return render(request, 'MedicineQA.html', {'user_name': user_name})

def sickness(request):
    user_name = request.session.get('user_name', '未设置用户')
    return render(request, 'SicknessQA.html', {'user_name': user_name})