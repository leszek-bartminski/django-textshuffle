import random
from django.shortcuts import render, redirect

def shuffle_text(word: str) -> str:
    """Shuffle inner letters of a single word (keep first and last).
    If word is less than 4 letters long, return unchanged word.
    """
    if len(word) <= 3:
        return word
    mid = list(word[1:-1])
    random.shuffle(mid)
    return word[0] + "".join(mid) + word[-1]

def index(request):
    """
    GET  -> show upload form
    POST -> read file, validate extension, shuffle words, save result in session, redirect to /result/
    """
    if request.method == "POST" and request.FILES.get("file"):
        file = request.FILES["file"]

        # Extra check: allow only .txt files
        if not file.name.lower().endswith(".txt"):
            # Render form again, show error message
            return render(request, "index.html", {
                "error": "Dozwolone są tylko pliki .txt"
            })

        # Read file content and decode UTF-8
        text = file.read().decode("utf-8")

        # Split into words, shuffle each, then join with spaces, handles more than one word input
        shuffled = " ".join(shuffle_text(w) for w in text.split())

        # Save result in session for the next view
        request.session["result"] = shuffled
        return redirect("result")

    # If GET or no file, just show form
    return render(request, "index.html")

def result(request):
    """
    Show the processed text. If no text in session, go back to the form.
    """
    txt = request.session.get("result")
    if not txt:
        return redirect("index")
    return render(request, "result.html", {"text": txt})
