class Solution:

    def encode(self, strs: List[str]) -> str:
        
        encoded = ""

        for string in strs: 
            encoded += f"{len(string)}#{string}"

        return (encoded)

    def decode(self, s: str) -> List[str]:

        decoded = []
        i = 0
        while i < len(s):
            j = s.find("#", i) # Search for hashtag string index starting at i
            length = int(s[i:j]) # We know that the length comes before the hashtag
            decoded.append(s[j+1:j+1+length]) # Add a slice from the index after the hastag to the characters after the hashtag
            i = j + 1 + length # Update to the next place in the string

        return(decoded)