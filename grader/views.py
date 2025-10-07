

# Create your views here.

import requests
from django.shortcuts import render
from django import forms

class RepoForm(forms.Form):
    username = forms.CharField(label='GitHub Username', max_length=100)
    repo = forms.CharField(label='Repo Name', max_length=100)

def check_repo(request):
    if request.method == 'POST':
        form = RepoForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            repo = form.cleaned_data['repo']
            url = f"https://api.github.com/repos/{username}/{repo}/contents"
            
            try:
                response = requests.get(url)
                response.raise_for_status()  # Raise error for bad status codes
                files = [item['name'] for item in response.json()]
                
                has_index_html = 'index.html' in files
                has_script_js = 'script.js' in files
                
                score = 0
                if has_index_html:
                    score += 10
                if has_script_js:
                    score += 10
                
                result = {
                    'index_html': 'Present' if has_index_html else 'Missing',
                    'script_js': 'Present' if has_script_js else 'Missing',
                    'score': score
                }
            except requests.exceptions.RequestException as e:
                result = {'error': str(e)}
            
            return render(request, 'grader/check_repo.html', {'form': form, 'result': result})
    else:
        form = RepoForm()
    
    return render(request, 'grader/check_repo.html', {'form': form})