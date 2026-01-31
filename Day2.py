s='AICW Training for BCA';
ex='Microsoft';
print(s.title());
print(s.upper());
print(s.lower());
print(s.replace('AICW','Microsoft'));
print(s.capitalize());
print(s.split());
print(s.split(' '));
print(s.split('B'));
ss=s.replace('A','@');
sss=s.split();
new='__'.join(sss);
print(new);
list=[True,1,2,100,'Bob','Alice'];
print(list[2:5]);
list.append(3.14);
list.insert(2,'charlie');
list.extend(['David','Eve']);
list.remove('Bob');
list1=list.pop();
print(list);
print(list1);
trup=(True,1,2,100,'Bob','Alice');
print(trup[3]);
Employee={"Name":"Johny","Age":20,"Salary":50000,"Company":["TCS","Google"]};
print(Employee.keys());
print(Employee.update({"age":25}));
print(Employee.values());
print(Employee);

s1={1,5,"bb"};
s2={3,5,"cc"};
s3=s1.union(s2);
print(s3);
s4=s1.intersection(s2);
s3.update({10,'dd'});
print(s3);

while True:
    age=int(input('Enter Age:'))
    if age==-1:
        break;
    if age<18:
        print('Your child..')
    elif age<60:
        print('Your are Adult now..');
    else:
        print('Senior citizen')

n=4;
for i in range(1,n+1):
    print('* '*i);
    