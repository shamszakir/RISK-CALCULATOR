#cyber security calculator
import pandas as pd
import matplotlib.pyplot as plt
calc_finish = False
data_inputted = 0
attack = {"databreach":
          {"impact":8,
           "likelyhood":8},
        "malware":{
           "impact":9,
           "likelyhood":6},
        "phising":{
            "impact":8,
            "likelyhood":5
        },
        "ddos":{
            "impact":7,
            "likelyhood":5
        }}

def cyber_calc(securityrisk_option):
    global calc_finish
    global total_risk
    total_risk = attack[securityrisk_option]["impact"] * attack[securityrisk_option]["likelyhood"]
    calc_finish = True
    print("calculation has been done")
    cont = input("do you want to see your table? [y/n]: ").lower()
    if cont == "y" or cont == "yes":
        cyber_table(securityrisk_option)
    else:   
        menu()

def cyber_table(securityrisk_option):
    global df
    data = {"Risk":[securityrisk_option],
            "impact":[attack[securityrisk_option]["impact"]],
            "threat":[attack[securityrisk_option]["likelyhood"]],
            "total":[total_risk]}
    df = pd.DataFrame(data)
    df.to_csv("cybercalc.csv",index=False,mode="a",header=False)
    print(f"\n{df}")
    menu()

def cyber_graph():
     dg = pd.read_csv("cybercalc.csv")
     fg = dg.drop_duplicates()
     riskname = fg["Risk"].tolist()
     total_y = fg["total"].tolist()
     label_name = []
     for i in range(len(riskname)):
          label_name.append(riskname[i])
     plt.bar(riskname,total_y,label=label_name)
     plt.legend()
     plt.show()#24
     with open("cybercalc.csv","r") as file:
          lines = file.readlines()

     del lines[1:10]#delete lines 1 and 10

     with open("cybercalc.csv","w") as file:
         file.writelines(lines) # saves the changes without it it wouldnt work
     menu()

def menu():
    global calc_finish
    global securityrisk_option
    #calc_finish = False
    securityrisk_option = input("\n---WELCOME TO CYBER=CALC---\n\n---What type of cyber attack are u looking for??---\n\n q is for quit -- g is to show graph: >>> ").lower().lstrip()
    if securityrisk_option == "databreach":
        cyber_calc("databreach")
    elif securityrisk_option == "malware":
        cyber_calc("malware")
    elif securityrisk_option == "phising":
        cyber_calc("phising")
    elif securityrisk_option == "g":
        cyber_graph()
    elif securityrisk_option == "q":
        with open("cybercalc.csv","r") as file:
            lines = file.readlines()
                     
        del lines[1:10]#delete lines 1 and 10
                     
        with open("cybercalc.csv","w") as file:
            file.writelines(lines)
        quit()
    while securityrisk_option != ("databreach","malware","phising","g","p"):
        print(f"sorry! we only have he option of databreach, malware, phising and ddos!!")
        securityrisk_option = input(">>> ")
        if securityrisk_option == "databreach":
            cyber_calc("databreach")
        elif securityrisk_option == "malware":
            cyber_calc("malware")
        elif securityrisk_option == "phising":
            cyber_calc("phising")
        elif securityrisk_option == "q":
            with open("cybercalc.csv","r") as file:
                       lines = file.readlines()
             
            del lines[1:10]#delete lines 1 and 10
             
            with open("cybercalc.csv","w") as file:
                      file.writelines(lines)
            quit()

menu()    
