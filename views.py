# tweets/views.py
def tweet_list(request):
    tweets = Tweet.objects.order_by('-created_at')
    return render(request, 'tweets/list.html', {'tweets': tweets})

def tweet_create(request):
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('tweet_list')  # or 'list' if your URL is named that
    else:
        form = TweetForm()
    return render(request, 'tweets/form.html', {'form': form})

