name = input('nhập tên bệnh nhân')
age = int(input('Nhập tuổi bệnh nhân'))
spo2 = int(input('nhập nồng độ oxi trong máu'))
heart = int(input('nhịp tim'))
bhyt = input('có hoặc bỏ qua')

if(spo2 < 90 or heart > 120):
    print('red')
elif(spo2 > 90 and spo2 < 95 or heart < 120 and heart > 100):
    print('ỷellow')
else:
    print('green')

if((age >= 80 and age < 150) or (age > 0 and age <= 6)):
    print('giảm 100%')
elif(bhyt == 'có'):
    print('giảm 50% do có bh')
else:
    print('không mua bh tính 100% tiền')