from django.forms import ModelForm
from .models import CreationPost

class CreationPostForm(ModelForm):
    '''ModelFormのサブクラス
    '''
    class Meta:
        '''ModelFormのインナークラス
        
        Attributes:
          model: モデルのクラス
          fields: フォームで使用するモデルのフィールドを指定
        '''
        model = CreationPost
        fields = ['category', 'title', 'comment', 'image1', 'image2']
