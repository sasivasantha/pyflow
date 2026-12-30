import datetime
import urllib.request
def download():
    print("Data downloading...")
    urllib.request.urlretrieve("https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv", "data.csv")
    print("Download ayindi")
def clean():
    print("Data cleaning...")
    with open("data.csv", "r") as f:
        lines = f.readlines()
    clean_lines = [line for line in lines if line.strip() != ""]
    with open("cleaned.csv", "w") as f:
        f.writelines(clean_lines)
    print("Total rows:", len(clean_lines))
def save():
    print("Data saving...")
    import os
    size = os.path.getsize("cleaned.csv")
    print("cleaned.csv size:", size, "bytes")
def email():
    print("Email sending...")
    with open("report.txt", "w") as f:
        f.write("Pipeline success ayindi\n")
        f.write("cleaned.csv ready\n")
    print("Report ready")
tasks = {
    "download": [],
    "clean": ["download"],
    "save": ["clean"],
    "email": ["save"],
}

def get_order(tasks):
    order = []
    visited = set()

    def visit(task):
        if task in visited:
            return
        for dep in tasks[task]:
            visit(dep)
        visited.add(task)
        order.append(task)

    for task in tasks:
        visit(task)
    return order

print(get_order(tasks))
functions = {
    "download": download,
    "clean": clean,
    "save": save,
    "email": email,
}
status = {}

for task in get_order(tasks):
    print("Running", task)
    success = False
    for attempt in range(3):
        try:
            functions[task]()
            success = True
            break
        except Exception as e:
            print("Failed, retrying...", attempt + 1)
    if success:
        status[task] = "success"
    else:
        status[task] = "failed"
        print(task, "fail ayindi, pipeline aapesthunna")
        break

print("Final status:", status)
with open("log.txt", "a") as f:
    f.write(str(datetime.datetime.now()) + " " + str(status) + "\n")