class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #make a dictionary of lists
        #iterate through the input 
        #if word.sorted() = in dictionary keys, (key).append(word) 
        #else, make new key with word.sorted() and append word to that key
        #create a 2d array with this dictionary 
        #return 2d array
        anagram_list = []
        for word in strs:
            char_list = sorted(word)
            sorted_word = "".join(char_list)
            anagram_list.append(sorted_word)
        
        anagram_set = set()
        for ana in anagram_list: 
            if ana not in anagram_set: 
                anagram_set.add(ana)
        
        anagram_dic = {y:[] for y in anagram_set}

        for bombo in strs:
            char_bombo = sorted(bombo)
            sorted_bombo = "".join(char_bombo)
            if sorted_bombo in anagram_dic: 
                    anagram_dic[sorted_bombo].append(bombo)
        
        return list(anagram_dic.values())




        