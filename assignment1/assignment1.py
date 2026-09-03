# I hope you accept this work; it's taken me a while to get to this but I am going to try and catch up
# #Task One
def hello():
    return "Hello!" 
print(hello())

#Task Two

def greet(name):
    return f"Hello, {name}!"

#Task Three

def calc(num1, num2, operation="multiply"):
    try:
        if operation == "add":
            return num1 + num2
        elif operation == "multiply":
            return num1 * num2
        elif operation == "subtract":
            return num1 - num2
        elif operation == "divide":
            return num1 / num2
        elif operation == "modulo":
            return num1 % num2
        elif operation == "int_divide":
            return num1 // num2
        elif operation == "power":
            return num1 ** num2

    except ZeroDivisionError:
        return "You can't divide by 0!"
    except TypeError:
        return "You can't multiply those values!"

 # Task Four

def data_type_conversion(value, data_type):
    try:
        if data_type == "int":
            return int(value)
        elif data_type == "float":
            return float(value)
        elif data_type == "str":
            return str(value)

    except ValueError:
        return f"You can't convert {value} into a {data_type}."   

#Task Five


def grade(*args):
    try:
        average = sum(args) / len(args)

        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    except TypeError:
        return "Invalid data was provided."
    
    #Task Six

def repeat(string, count):
    result = ""

    for i in range(count):
        result += string

    return result

# Task Seven

def student_scores(operation, **kwargs):
    if operation == "mean":
        return sum(kwargs.values()) / len(kwargs)

    elif operation == "best":
        best_student = ""
        best_score = -1

        for name, score in kwargs.items():
            if score > best_score:
                best_score = score
                best_student = name

        return best_student


# Task Eight

def titleize(title):
    little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]
    words = title.split()

    for i, word in enumerate(words):
        if i == 0 or i == len(words) - 1:
            words[i] = word.capitalize()
        elif word not in little_words:
            words[i] = word.capitalize()

    return " ".join(words)


# Task Nine

def hangman(secret, guess):
    result = ""

    for letter in secret:
        if letter in guess:
            result += letter
        else:
            result += "_"

    return result

    # Task Ten

def pig_latin(sentence):
    vowels = "aeiou"
    words = sentence.split()
    result = []

    for word in words:
        if word[0] in vowels:
            new_word = word + "ay"

        else:
            consonants = ""
            i = 0

            while i < len(word) and word[i] not in vowels:
                if word[i:i + 2] == "qu":
                    consonants += "qu"
                    i += 2
                    break

                consonants += word[i]
                i += 1

            new_word = word[i:] + consonants + "ay"

        result.append(new_word)

    return " ".join(result)