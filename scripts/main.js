function Equilikely(a, b) {
	console.assert(a <= b, a, b);
	return a + Math.floor((b - a + 1) * Math.random());
}

const phrases = [
		 "Progamer [<i>sic</i>]",
		 "Non-Newtonian gender fluid",
		 "Script kitty",
		 "Existence precedes essence",
		 "I'm on duck tales",
		 "Linked lists aren't real",
		 "FFT: Fast Fourier Transgender",
		]
let randTitle = document.querySelector("h4#randtitle");
randTitle.innerHTML = phrases[Equilikely(0, phrases.length - 1)];
