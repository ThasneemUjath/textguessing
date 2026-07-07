from django.shortcuts import redirect, render
from .forms import GuessForm
from .models import Guess
import os
import pickle

ML_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "ML")

clf = pickle.load(open(os.path.join(ML_DIR, "20newsgroups.pickle"), "rb"))

vectorizer = pickle.load(open(os.path.join(ML_DIR, "20newsgroups_fitted_vectorizer.pickle"), "rb"))

target_names = pickle.load(open(os.path.join(ML_DIR, "20newsgroups_target_names.pickle"), "rb"))

# Create your views here.
def guessFormView(request):

    form = GuessForm()
    prediction = None

    if request.method == 'POST':

        form = GuessForm(request.POST)

        if form.is_valid():

            instance = form.save()      # Saves the user's input

            user_text = instance.ip

            text_vec = vectorizer.transform([user_text])

            pred = clf.predict(text_vec)

            prediction = target_names[pred[0]]

    return render(
        request,
        'text.html',
        {
            'form': form,
            'prediction': prediction
        }
    )

def showView(request):
    obj = Guess.objects.all()
    template_name = 'show.html'
    context = {'obj': obj}
    return render(request, template_name, context)

# Create your views here.
