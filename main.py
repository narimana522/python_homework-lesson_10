# def total_calculate(count=5):
#     total = 0

#     for i in range(count):
#         num = int(input("Enter number:"))
#         total += num

#     return total


# print(total_calculate())





# def separate_even_odd(*args):

#       even_list = []
#       odd_list = []
           
#       for i in args:
#          if i % 2 == 0:
#           even_list.append(i)
#          else:
#            odd_list.append(i)

#       return even_list, odd_list

# print(separate_even_odd(1,2,3,4,5,6,7,8,9,10))



# def count_words(sentence):
#     sentence = sentence.lower()
#     words = sentence.replace(".", "").split()

#     word_count = {}

#     for word in words:
#         if word in word_count:
#             word_count[word] += 1
#         else:
#             word_count[word] = 1

#     return word_count


# text = input("Enter sentence: ")
# print(count_words(text))




# from functools import reduce

# products = [
#     {"name": "Laptop", "price": 1200},
#     {"name": "Mouse", "price": 15},
#     {"name": "Keyboard", "price": 25},
#     {"name": "Monitor", "price": 150},
#     {"name": "Power", "price": 100},
#     {"name": "Pad", "price": 10},
# ]


# filtered_products = list(filter(lambda p: p["price"] < 100, products))
# print("price less than 100:")
# print(filtered_products)


# mapped_products = list(map(lambda p: f'{p["name"]} - {p["price"]}', products))
# print("\nProduct names and prices:")
# print(mapped_products)


# sorted_products = sorted(products, key=lambda p: p["price"])
# print("\nSorted procuts:")
# print(sorted_products)


# total_price = reduce(lambda total, p: total + p["price"], products, 0)
# print("\nAll prudoct price:")
# print(total_price)



def sum_numbers(n):
    if n == 1:
        return 1
    return n + sum_numbers(n - 1)


print(sum_numbers(4))
