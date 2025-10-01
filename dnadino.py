def longest_common_subsequence(char_list1, char_list2):
    m, n = len(char_list1), len(char_list2)

    dp = [[0] * (n+1) for _ in range(m+1)]

    for i in range(m):
        for j in range(n):
            if char_list1[i] == char_list2[j]:
                dp[i+1][j+1] = dp[i][j] + 1
            else:
                dp[i+1][j+1] = max(dp[i][j+1], dp[i+1][j])

    return dp[m][n]

def main():
    ## dr. glord says the fossils belonged to the kaijasaurus rex
    ## prof zex says they were from intergalactic duckosaurus
    ##find longest common subsequence
    test_cases = int(input()) #expected input: >1, <100
    for test in range(test_cases):
        seq1 = input().strip() 
        seq2 = input().strip() 
        seq1 = list(seq1)
        seq2 = list(seq2)
        result = longest_common_subsequence(seq1, seq2)
        print("Case " + str(test+1) +": " + str(result))


if __name__ == "__main__":
    main()