# tweets/forms.py
import re
from django import forms
from .models import Tweet

class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ['content', 'image']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3, 'placeholder': "What's happening?"})
        }

    def clean_content(self):
        content = self.cleaned_data.get('content', '')
        banned = ['shit', 'fuck', 'bobo']

        # \b catches word boundaries so "shit!" or "(fuck)" are blocked;
        # case-insensitive search
        pattern = r'\b(' + '|'.join(re.escape(w) for w in banned) + r')\b'
        if re.search(pattern, content, flags=re.IGNORECASE):
            raise forms.ValidationError(
                "Your tweet contains banned words. Please remove offensive words."
            )
        return content
