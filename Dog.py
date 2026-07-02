class Dog:
	classification = 'mammal'
	diet = 'carnivorous'
	def __init__(self,name,breed,age,weight):
		self.name = name
		self.breed = breed
		self.age = age
		self.weight = weight

dog1 = Dog('Tommy','German Shepherd',6,36)
dog2 = Dog('Sheru','Labrador',5,29)
print(f'The name of the first dog is: ', dog1.name)
print(f'The name of second dog is: ', dog2.name)
print(f'The breed of {dog1.name} is: ', dog1.breed)
print(f'The breed of {dog2.name} is: ', dog2.breed)
print(f'The age of {dog1.name} is: ', dog1.age)
print(f'The age of {dog2.name} is: ', dog2.age)
print(f'The weight of {dog1.name} is: ', dog1.weight)
print(f'The weight of {dog2.name} is: ', dog2.weight)
print(f'The class of {dog1.name} is: ', dog1.classification)
print(f'The class of {dog2.name} is also : ', dog2.classification)
print(f'The diet of {dog1.name} is: ', dog1.diet)
print(f'The diet of {dog2.name} is: ', dog2.diet)
