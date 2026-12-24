# 17.1. Другие языки: измените вызов API в программе python_repos.py так, чтобы на диаграмме отображались самые популярные проекты на других языках. Попробуйте такие языки, как JavaScript, Ruby, C, Java, Perl, Haskell и Go.
import requests
from plotly 
import offline

languages = ['javascript', 'ruby', 'c', 'java', 'perl', 'haskell', 'go']

for language in languages:
    url = f'https://api.github.com/search/repositories?q=language:{language}&sort=stars'
    headers = {'Accept': 'application/vnd.github.v3+json'}
    r = requests.get(url, headers=headers)
    print(f"{language}: status code {r.status_code}")

    response_dict = r.json()
    repo_dicts = response_dict['items']

    repo_links, stars, labels = [], [], []
    for repo_dict in repo_dicts:
        repo_name = repo_dict['name']
        repo_url = repo_dict['html_url']
        repo_links.append(f"<a href='{repo_url}'>{repo_name}</a>")
        stars.append(repo_dict['stargazers_count'])

        owner = repo_dict['owner']['login']
        description = repo_dict['description']
        labels.append(f"{owner}<br />{description}")

    data = [{
        'type': 'bar',
        'x': repo_links,
        'y': stars,
        'hovertext': labels,
        'marker': {
            'color': 'rgb(60, 100, 150)',
            'line': {'width': 1.5, 'color': 'rgb(25, 25, 25)'},
        },
        'opacity': 0.6,
    }]

    my_layout = {
        'title': f'Most-Starred {language} Projects on GitHub',
        'titlefont': {'size': 28},
        'xaxis': {'title': 'Repository', 'titlefont': {'size': 24},
                  'tickfont': {'size': 14}},
        'yaxis': {'title': 'Stars', 'titlefont': {'size': 24},
                  'tickfont': {'size': 14}},
    }

    fig = {'data': data, 'layout': my_layout}
    offline.plot(fig, filename=f'{language}_repos.html')