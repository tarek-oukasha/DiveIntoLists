friends = ["ahmed","yassir","muhammad","filip"]
print(friends)

#print ahmed
print(friends[0])

#print muhammad
print(friends[2])

#add a new friend to the list
friends.append("khaled")
print(friends)

#create a new list of friends which contain 3 friends
newfriends = ["majd","raed","ram"]

#add the new frinds to the friends list

#friends.append(newfriends)
#the append didnt work because it was adding the entire list as one item

friends.extend(newfriends)
print(friends)

#remove a friends from the list
friends.remove("majd")
print(friends)

#remove the first friend
friends.remove(friends[0])
print(friends)