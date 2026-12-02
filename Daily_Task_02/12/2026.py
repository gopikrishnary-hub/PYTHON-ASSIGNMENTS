#1.question

student_name = input("what is your name? ")
marks = []

for i in range(1, 6):
    mark =int(input("what are all your 5 subj marks type one by one?"))
    marks.append(mark)

total = sum(marks)
average = total / 5


Highest_mark = max(marks)
lowest_mark = min(marks)

Marks_in_asending_order = sorted(marks)

tuple_conversion = tuple(marks)


print(f"\nstudent_name: {student_name}\nTotal_marks: {total}\nAverage_marks: {average}\nHighest_mark: {Highest_mark}\nLowest_mark: {lowest_mark}\nMarks in ascending: {Marks_in_asending_order}\nTuple: {tuple_conversion}")
------------------------------------------------------------------------------------------------------------------------------
#2.question
customer_name = input("what is your name? ")
product_name = []

for i in range(1, 6):
    Added_product = input(f"Enter product {i}: ")
    product_name.append(Added_product)

print(f"list of 5 products: {product_name}")


Added_product_name = input("add your 6th product? ")
product_name.append(Added_product_name)

remove_product = input("which product you want to remove? ")
if remove_product in product_name:
    product_name.remove(remove_product)
    print(f"'{remove_product}' removed successfully.")
else:
    print(f"'{remove_product}' not found .")

search_product = input("Enter a product name to check availability: ")
if search_product in product_name:
    print(f"Yes, '{search_product}' is available.")
else:
    print(f"No, '{search_product}' is not available.")

total_products = len(product_name)
product_name_tuple = tuple(product_name)


uppercase_products = [product.upper() for product in product_name]


print(f"Customer Name: {customer_name}")
print(f"Total Products: {total_products}")
print(f"Final Cart (Tuple): {product_name_tuple}")
print(f"Products in Uppercase: {uppercase_products}")
