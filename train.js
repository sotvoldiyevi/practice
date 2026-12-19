// TASK K

// Berilayotgan parametr tarkibida nechta unli harf bor 
// ekanligini aniqlovchi function tuzing.
// Masalan: countVowels("string") return 1

// function countVowels(str) {
//     let lowStr = str.toLowerCase()
//     let count = 0;
//     for(let char of lowStr) {
//         if(char === "a" || char === "o" || char === "e" || char === "i" || char === "u" || char === "y") {
//             count++
//         }
//     }
//     return count
// }
// const result = countVowels("agentic")
// console.log(result)

// function countVowels(str) {
// 	count = ''
// 	vowels = 'aeiouAEIOU'
// 	for (let i = 0; i < str.length; i++) {
// 		if (vowels.includes(str[i])) {
// 			count++
// 		}
// 	}
// 	return count
// }
// console.log(countVowels('agentic'))

// TASK F

// Yagona string argumentga ega findDoublers nomli function tuzing.
// Agar stringda bittadan ortiq bir xil 
// harflar ishtirok etgan bo'lsa true yokida false natija qaytarsin.
// Masalan: findDoublers("hello") return true

// function findDoublers(str) {
// 	for (let i = 0; i < str.length; i++) {
// 		for (let j = i + 1; j < str.length; j++) {
// 			if (str[i] === str[j]) {
// 				return true
// 			}
// 		}
// 	}
// 	return false
// }
// function findDoublers(str) {
// 	for (let i = 0; i < str.length; i++) {
// 		for (let j = i + 1; j < str.length; j++) {
// 			if (str[i] === str[j]) {
// 				return true
// 			}
// 		}
// 	}
// 	return false
// }

// const result = findDoublers('hello')
// console.log(result)
// const result = findDoublers('hello')
// console.log(result)