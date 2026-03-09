from tabulate import tabulate

def print_table(data):

    headers = [
        "Метод",
        "Тип",
        "4","5","6","7","8","9"
    ]

    table = []

    for method, values in data.items():

        table.append([method, "МО"] + values["mu"])
        table.append(["", "Д"] + values["sigma"])

    print(tabulate(table, headers=headers, tablefmt="grid"))
    
def compilateDate(mu_beam,beam,mu_deapth,deapth,mu_width,width,mu_parallel,parallel):
    
    data = {
        "По лучу":{
            "mu": mu_beam,
            "sigma":beam
            },

        "В глубину":{
            "mu": mu_deapth,
            "sigma":deapth
            },
        "Параллельный":{
            "mu": mu_parallel,
            "sigma":parallel
            },
        "В Ширину":{
            "mu": mu_width,
            "sigma":width
            }
        }
    print_table(data)