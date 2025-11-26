from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from .forms import SignUpForm


# ---- サインアップ ----
def signup(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()  # 保存してユーザー作成
            login(request, user)  # ログインさせる

            # ▼ 登録完了メールを送信
            send_mail(
                subject="【登録完了】アカウントの作成が完了しました",
                message=(
                    f"{user.username} 様\n\n"
                    "この度はアカウントをご登録いただきありがとうございます。\n"
                    "アカウントの作成が正常に完了しました。\n\n"
                    "今後ともよろしくお願いいたします。"
                ),
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[user.email],  # 登録したメールアドレスへ送信
                fail_silently=False,
            )

            # ▼ 完了ページへ遷移
            return redirect("accounts:signup_success")

    else:
        form = SignUpForm()

    return render(request, "accounts/signup.html", {"form": form})


# ---- ログイン ----
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('bbs:index')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})


# ---- ログアウト ----
def logout_complete(request):
    return render(request, "accounts/logout.html")


# ---- 問い合わせ ----
def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        send_mail(
            subject=f"お問い合わせ from {name}",
            message=f"【名前】{name}\n【メール】{email}\n\n--- 内容 ---\n{message}",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[ settings.EMAIL_HOST_USER ],
        )
        
        return render(request, "accounts/contact_done.html")
    
    return render(request, "accounts/contact.html")


# ---- サインアップ完了ページ ----
def signup_success(request):
    return render(request, "accounts/signup_success.html")
