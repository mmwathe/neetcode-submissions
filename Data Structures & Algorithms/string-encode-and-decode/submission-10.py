class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for string in strs:
            result += f"{len(string)}#{string}"
        return result

    def decode(self, s: str) -> List[str]:
        result = []

        i = 0

        while(i < len(s)):
            j = i

            while(s[j]!="#"):
                j+=1
            
            string_length = int(s[i:j])
            result.append(s[j+1:j+string_length+1])
            i = j+string_length+1
        
        return result
