loss=1.0
total=0
for training in range(1,11):
    loss=loss*0.8
    total+=loss
    print(f"epoch:{training},loss {loss=:.2f}")
print(f"total loss:{total:.2f}")
    
