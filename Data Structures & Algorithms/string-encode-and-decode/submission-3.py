class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ""
        for word in strs: 
            string += str(len(word)) + "#" + word
        return string


    def decode(self, s: str) -> List[str]:
        i = 0
        out = []

        while i < len(s): 
            j = i

            while s[j] != "#":
                j+=1

            num = int(s[i:j])

            out.append(s[j+1:j+1+num])

            i = j + num + 1
            
        return out

            


        
       