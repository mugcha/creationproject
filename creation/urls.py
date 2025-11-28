from django.urls import path
from . import views

app_name = 'creation'

urlpatterns = [
    path('', views.IndexView.as_view(), name = 'index'),
        # 写真投稿ページへのアクセスはviewsモジュールのCreatePhotoViewを実行
    path('post/', views.CreateCreationView.as_view(), name='post'),
    # 投稿完了ページへのアクセスはviewsモジュールのPostSuccessViewを実行
    path('post_done/',
         views.PostSuccessView.as_view(),
         name='post_done'),
    path('creation/<int:category>',
         views.CategoryView.as_view(),
         name = 'creations_cat'
         ),
    path('user-list/<int:user>',
         views.UserView.as_view(),
         name='user_list'
         ),
    path('creation-detail/<int:pk>',
         views.DetailView.as_view(),
         name='creation_detail'
         ),
    path('mypage/',
         views.MypageView.as_view(),
         name='mypage'),
    path('creation/<int:pk>/delete/',
         views.CreationDeleteView.as_view(),
         name='creation_delete'),
    
]
