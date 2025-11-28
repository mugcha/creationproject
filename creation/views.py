from django.shortcuts import render
from django.views.generic import TemplateView,ListView
# django.views.genericからCreateViewをインポート
from django.views.generic import CreateView
# django.urlsからreverse_lazyをインポート
from django.urls import reverse_lazy

from .forms import CreationPostForm
# method_decoratorをインポート
from django.utils.decorators import method_decorator
# login_requiredをインポート
from django.contrib.auth.decorators import login_required

from .models import CreationPost

from django.views.generic import DetailView

from django.views.generic import DeleteView

# Create your views here.
class IndexView(ListView):
    template_name = 'index.html'
    # モデルBlogPostのオブジェクトにorder_by()を適用して
    # 投稿日時の降順で並べ替える
    queryset = CreationPost.objects.order_by('-posted_at')
    paginate_by = 9


# ログイン状態でなければsettings.pyのLOGIN_URLにリダイレクトされる
@method_decorator(login_required, name='dispatch')
class CreateCreationView(CreateView):
    '''写真投稿ページのビュー
    
    CreationPostFormで定義されているモデルとフィールドと連携して
    投稿データをデータベースに登録する
    
    Attributes:
      form_class: モデルとフィールドが登録されたフォームクラス
      template_name: レンダリングするテンプレート
      success_url: データベスへの登録完了後のリダイレクト先
    '''

    form_class = CreationPostForm
    # レンダリングするテンプレート
    template_name = "post_Creation.html"
    # フォームデータ登録完了後のリダイレクト先
    success_url = reverse_lazy('creation:post_done')

    def form_valid(self, form):
        '''CreateViewクラスのform_valid()をオーバーライド
        
        フォームのバリデーションを通過したときに呼ばれる
        フォームデータの登録をここで行う
        
        parameters:
          form(django.forms.Form):
            form_classに格納されているCreationPostFormオブジェクト
        Return:
          HttpResponseRedirectオブジェクト:
            スーパークラスのform_valid()の戻り値を返すことで、
            success_urlで設定されているURLにリダイレクトさせる
        '''
        # commit=FalseにしてPOSTされたデータを取得
        postdata = form.save(commit=False)
        # 投稿ユーザーのidを取得してモデルのuserフィールドに格納
        postdata.user = self.request.user
        # 投稿データをデータベースに登録
        postdata.save()
        # 戻り値はスーパークラスのform_valid()の戻り値(HttpResponseRedirect)
        return super().form_valid(form)

class PostSuccessView(TemplateView):
    '''投稿完了ページのビュー
    
    Attributes:
      template_name: レンダリングするテンプレート
    '''
    # index.htmlをレンダリングする
    template_name ='post_success.html'
    
class CategoryView(ListView):
    template_name = 'index.html'
    paginate_by = 9
    
    def get_queryset(self):
      category_id = self.kwargs['category']
      categories = CreationPost.objects.filter(
        category = category_id).order_by('-posted_at')
      
      return categories
    
class UserView(ListView):
  template_name='index.html'
  paginate_by=9
  def get_queryset(self):
    user_id=self.kwargs['user']
    user_list=CreationPost.objects.filter(
      user=user_id).order_by('-posted_at')
    return user_list
  
class DetailView(DetailView):
  template_name='detail.html'
  model=CreationPost
  
class MypageView(ListView):
  template_name='mypage.html'
  paginate_by=9
  def get_queryset(self):
    queryset=CreationPost.objects.filter(
      user=self.request.user).order_by('-posted_at')
    return queryset

class CreationDeleteView(DeleteView):
  model=CreationPost
  template_name='creation_delete.html'
  success_url=reverse_lazy('creation:index')
  def delete(self,request,*args,**kwargs):
    return super().delete(request,*args,**kwargs)