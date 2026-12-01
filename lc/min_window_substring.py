"""
we need return the longest substring which has the minimum substring copntaing the elements tht are in t

input =
S = 'ADOBECODEBANC'
T = 'ABC'

OUTPUT = BANC

'BANC' CONTAINS A,B,C

"""
from collections import Counter
s = "wegdtzwabazduwwdysdetrrctotpcepalxdewzezbfewbabbseinxbqqplitpxtcwwhuyntbtzxwzyaufihclztckdwccpeyonumbpnuonsnnsjscrvpsqsftohvfnvtbphcgxyumqjzltspmphefzjypsvugqqjhzlnylhkdqmolggxvneaopadivzqnpzurmhpxqcaiqruwztroxtcnvhxqgndyozpcigzykbiaucyvwrjvknifufxducbkbsmlanllpunlyohwfsssiazeixhebipfcdqdrcqiwftutcrbxjthlulvttcvdtaiwqlnsdvqkrngvghupcbcwnaqiclnvnvtfihylcqwvderjllannflchdklqxidvbjdijrnbpkftbqgpttcagghkqucpcgmfrqqajdbynitrbzgwukyaqhmibpzfxmkoeaqnftnvegohfudbgbbyiqglhhqevcszdkokdbhjjvqqrvrxyvvgldtuljygmsircydhalrlgjeyfvxdstmfyhzjrxsfpcytabdcmwqvhuvmpssingpmnpvgmpletjzunewbamwiirwymqizwxlmojsbaehupiocnmenbcxjwujimthjtvvhenkettylcoppdveeycpuybekulvpgqzmgjrbdrmficwlxarxegrejvrejmvrfuenexojqdqyfmjeoacvjvzsrqycfuvmozzuypfpsvnzjxeazgvibubunzyuvugmvhguyojrlysvxwxxesfioiebidxdzfpumyon"
t = "ozgzyywxvtublcl" 
if not s or not t:
    print('')
need = Counter(t)
have = Counter()
ans = ''
min_text = float('inf')
left = 0
for right in range(len(s)):
    have[s[right]] += 1
    while have >= need and left <= right:
        window =s[left:right+1] 
        if len(window)<min_text:
            min_text = len(window)
            ans = window
        have[s[left]] -= 1
        left+=1
print(ans)