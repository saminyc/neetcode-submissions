class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs) {
       const res={}// Dict
       for(let s of strs){
        const sortedS = s.split('').sort().join('');
        if(!res[sortedS]){// if not inside Map already 
        res[sortedS]=[] // add them
        }
        // if already inside
        res[sortedS].push(s)
       }
       return Object.values(res)

    }
}
