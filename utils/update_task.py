
# The user must be able to select the id of the task they wish to update
# The function in requests to issue a PUT request it literealy put.
# response = requests.put(URL, json=your_data)


import requests

URL = "http://127.0.0.1:5000/tasks"

def update_task(name, summary, description, id):
    task_data = {
        "name": name,
        "summary": summary,
        "description": description,
        "id": id
    }
    response = requests.put(URL, json=task_data)
    if response.status_code == 204:
        print("Task Successfully updated!")
    else:
        print("Task updating failed.")

if __name__ == "__main__":
    print("Update task:")
    id = input ("ID: ")
    name = input(" New Name: ")
    summary = input(" New Summary: ")
    description = input(" New Description: ")
    update_task(name, summary, description, id)
  
