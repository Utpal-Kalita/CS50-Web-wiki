from django.shortcuts import render, redirect
import markdown2
from . import util
from django.http import HttpResponse
import random


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    content = util.get_entry(title) 
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": f"The page '{title}' does not exist."
        }, status=404)
    else:
        html_content = markdown2.markdown(content)
        return render(request, "encyclopedia/entry.html", {
            "title": title,
            "content": html_content
        })

def search(request):
    query = request.GET.get('q', '').strip()
    query_lower = query.lower()

    all_entries = util.list_entries()
    all_entries_lower = [items.lower() for items in all_entries]
    if query_lower in all_entries_lower: 
        return redirect('entry', title=query) 
    else:
        partial_matches = []
        for item in all_entries:
            if query_lower in item.lower():
                partial_matches.append(item)
        return render(request, "encyclopedia/search_results.html", {
            "matches": partial_matches,
            "query": query
        })

def create(request):
    if request.method=="POST":
        title = request.POST.get('title').strip()
        content = request.POST.get('content').strip()

        if util.get_entry(title) is not None:
            return render(request, "encyclopedia/create.html", {
            "error": "An entry with this title already exists.",
            "title": title,
            "content": content
            })
        
        else:
            util.save_entry(title, content)
            return redirect("entry", title=title)

    return render(request, "encyclopedia/create.html")

def random_page(request):
    pages = util.list_entries()
    random_page_title = random.choice(pages)
    return redirect("entry", title=random_page_title)


def edit(request, title):
    content = util.get_entry(title)

    if request.method=="POST":
        title = request.POST.get('title').strip()
        content = request.POST.get('content').strip()

        saved = util.save_entry(title, content)
        return redirect("entry", title=title)

    else:
        return render(request, "encyclopedia/edit.html", {

            "title": title,

            "content": content

        })



