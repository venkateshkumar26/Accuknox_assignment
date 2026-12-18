from api import get_data_from_api
from matplotlib import pyplot as plt


def calculate_average():
    resp=get_data_from_api()
    data=[(stud["score"],stud["gender"]) for stud in resp["data"]]
    print (data)
    if len(data)==0:
        return 0
    avg_male_score=sum(score for score, gender in data if gender.lower()=="male")/len([score for score, gender in data if gender.lower()=="male"])
    avg_female_score=sum(score for score, gender in data if gender.lower()=="female")/len([score for score, gender in data if gender.lower()=="female"])
    return avg_male_score, avg_female_score
    

def visualize_data():
    avg_male_score, avg_female_score=calculate_average()
    categories = ["Male", "Female"]
    scores = [avg_male_score, avg_female_score]
    bars = plt.bar(categories, scores, color=["blue","pink"], width=0.5)
    plt.xlabel("Gender")
    plt.ylabel("Average Score")
    plt.title("Average Scores by Gender")
    for bar in bars:
        height = bar.get_height()
        plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:.1f}",
        ha="center",
        va="bottom"
    )

    plt.show()
    
if __name__=="__main__":
    visualize_data()
    