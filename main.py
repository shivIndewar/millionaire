questions = [
    ["Who is shahrukh khan?", "WWE wrestler","Actor","Austrant","Plumber",2],
    ["Who is the president of USA?", "Donald Trump","Barack Obama","Joe Biden","George Bush",3],
    ["Who is the prime minister of India?", "Narendra Modi","Rahul Gandhi","Arvind Kejriwal","Sonia Gandhi",1],
    ["Who is the prime minister of UK?", "Rishi Sunak","Liz Truss","Boris Johnson","David Cameron",1],
    ["Who is the prime minister of Canada?", "Justin Trudeau","Stephen Harper","Jean Chrétien","Paul Martin",1],      
    ["Who is the prime minister of Australia?", "Scott Morrison","Anthony Albanese","Malcolm Turnbull","Julia Gillard",2],
    ["Who is the prime minister of Japan?", "Fumio Kishida","Shinzo Abe","Yoshihide Suga","Junichiro Koizumi",1],
    ["Who is the prime minister of Germany?", "Olaf Scholz","Angela Merkel","Gerhard Schröder","Helmut Kohl",1],
    ["Who is the prime minister of France?", "Emmanuel Macron","François Hollande","Nicolas Sarkozy","Jacques Chirac",1],
    ["Who is the prime minister of Italy?", "Giorgia Meloni","Mario Draghi","Giuseppe Conte","Matteo Renzi",1]      
]

prizes=[100000, 500000, 1000000, 2000000, 5000000, 10000000,   
         20000000, 50000000, 100000000, 200000000,
         500000000]
sum = 0
for question in questions:
    i = 0
    print(question[0])
    print("1.", question[1])
    print("2.", question[2])
    print("3.", question[3])
    print("4.", question[4])
    
    answer = int(input("Enter your answer (1-4): "))
    
    if answer == question[5]:
        print("Correct!\n")
    else:
        print(f"Wrong! The correct answer is {question[5]}.\n")
        break
        
    sum += prizes[i]
    i += 1

print(f"Your total prize money is: {sum}")  