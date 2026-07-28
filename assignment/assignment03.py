# BLUEPRINT | DONT EDIT
import requests

movie_ids = [238, 680, 550, 185, 641, 515042, 152532, 120467, 872585, 906126, 840430]

# /BLUEPRINT

# 👇🏻 YOUR CODE 👇🏻:
# https://nomad-movies-2.nomadcoders.workers.dev/movies/{}
"""
평점이 가장 높은 영화의 제목 top_title
모든 영화의 평점 평균 average_rating
평점이 7점 이상인 영화의 개수 highly_rated_count
"""
highly_rated_count = 0
average_rating = 0
top_title = ""
top_title_rating = 0
for movie_id in movie_ids:
    url = f"https://nomad-movies-2.nomadcoders.workers.dev/movies/{movie_id}"
    response = requests.get(url=url)
    data = response.json()
    # 영화의 세부정보를 얻은 후 title, overview, vote_average를 프린트 하세요
    print(
        f'title: {data["title"]}\noverview: {data["overview"]}\nvote_average: {data["vote_average"]}'
    )
    average_rating += float(data["vote_average"])
    if top_title_rating < float(data["vote_average"]):
        top_title_rating = float(data["vote_average"])
        top_title = data["title"]

    if float(data["vote_average"]) >= 7.0:
        highly_rated_count += 1


print("highly_rated_count: ", highly_rated_count)
print(
    "average_rating: ",
    float(average_rating / len(movie_ids)),
)
print("top title: ", top_title)


# /YOUR CODE
