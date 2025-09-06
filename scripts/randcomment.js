const phrases = [
	 "progamer [<i>sic</i>]",
	 "non-Newtonian gender fluid",
	 "script kitty :3",
	 "existence precedes essence",
	 "I'm on duck tales",
	 "linked lists aren't real",
	 "FFT: Fast Fourier Transgender",
	 "tomorrow isn't promised.",
	 "sleep is for the weak (me)",
	 "I use Arch, btw (these statements may be false or misleading)",
	 "trans rights are human rights",
	 "although of course you end up becoming yourself",
	 "c++utie",
	 "Weird Al is here. The only escape is living in an Amish Paradise",
]
let randcommentElem = document.querySelector("#randcomment");
randcommentElem.innerHTML = "/* " + phrases[Math.floor(phrases.length * Math.random())] + " */";
