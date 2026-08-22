def palindrome(check):
    if len(check)<=1:
        return True
    if check[0]!=check[-1]:
        return False
    return palindrome(check[1:-1])
print(palindrome("malayalam"))