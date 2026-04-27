print("{}".format("hello"))
print("I like an {} very {}.".format("ice","much"))
print("1st={1},2nd={0},3rd={third}".format(1,2,third="3"))
print("1st={0:2d},2nd={1:2f}".format(1,2.444))
print("x={a:2d},y={b:6.2f}".format(a=1,b=2.444))
dict={"a":1,"b":2}
list=[3,4]
str="hello"
print("a={0[a]},b={0[b]},c={1[0]},d={1[1]},st={2}".format(dict,list,str))
tup=(1,2)
set1={1,2,2}
print("t={0[1]},set1={1}".format(tup,set1))