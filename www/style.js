const el = document.querySelector('.Intro_wellcome_text');
    setInterval(() => {
      const jitter = (Math.random() * 0.6 + 0.7).toFixed(2);
      el.style.filter = `drop-shadow(0 0 ${16 * jitter}px rgb(0, 0, 0))`;
      el.style.textShadow = `0 0 1px #fff, 0 0 ${15 * jitter}px #00f, 0 0 ${27 * jitter}px #00f, 0 0 ${40 * jitter}px #00f`;
    }, 160);


const al = document.querySelector('.name');
    setInterval(() => {
      const jitter = (Math.random() * 0.6 + 0.7).toFixed(2);
      al.style.filter = `drop-shadow(0 0 ${8 * jitter}px #00f)`;
      al.style.textShadow = `0 0 1px #fff, 0 0 ${15 * jitter}px #00f, 0 0 ${27 * jitter}px #00f, 0 0 ${40 * jitter}px #00f`;
    }, 160);



const cpuInfoElement = document.getElementById("cpuInfo");
    const ramInfoElement = document.getElementById("ramInfo");

    const cpuDetails = `The Real Time CPU Usage - This JARVIS catches real time CPU usage`;

    const ramDetails = `The Real Time RAM Usage - This JARVIS catches real time RAM usage`;

    function typeText(element, text, delay, speed) {
      setTimeout(() => {
        element.style.opacity = 1; // make visible after delay
        element.style.animation = `typing ${text.length / 8}s steps(${text.length}) forwards, blink 0.6s step-end infinite`;
        let i = 0;
        const interval = setInterval(() => {
          element.textContent = text.substring(0, i);
          i++;
          if (i > text.length) clearInterval(interval);
        }, speed);
      }, delay);
    }

    // Start typing with delay (6.7s for CPU, 10s for RAM)
    typeText(cpuInfoElement, cpuDetails, 21000, 25);
    typeText(ramInfoElement, ramDetails, 22500, 18);


    const radius = 60;
    const circumference = 2 * Math.PI * radius;

    const circles = {
      cpu: document.getElementById("cpuCircle"),
      ram: document.getElementById("ramCircle")
    };

    circles.cpu.style.strokeDasharray = circumference;
    circles.ram.style.strokeDasharray = circumference;

    circles.cpu.style.strokeDashoffset = circumference;
    circles.ram.style.strokeDashoffset = circumference;

    function setProgress(circle, percent) {
      const offset = circumference - (percent / 100) * circumference;
      circle.style.strokeDashoffset = offset;
    }



    // Update every second
    setInterval(async () => {
      try {
        const data = await eel.get_system_stats()();
        document.getElementById("cpuLabel").innerText = `CPU USAGE ${data.cpu}%`;
        document.getElementById("ramLabel").innerText = `RAM USAGE ${data.ram}%`;
        document.getElementById("netLabel").innerText = ` ↓${(data.net_recv / 1024 / 1024).toFixed(2)}MB ↑${(data.net_sent / 1024 / 1024).toFixed(2)}MB`;
        document.getElementById("batLabel").innerText = ` ${data.battery !== null ? data.battery + '%' : 'Desktop Mode'}`;

        setProgress(circles.cpu, data.cpu);
        setProgress(circles.ram, data.ram);
      } catch (err) { console.error("Error fetching system stats:", err); }
    }, 1000);

    const NetDiv = document.getElementById('Net');
    function updateNet() {
      if (navigator.onLine) {
        NetDiv.textContent = "Online";
        NetDiv.classname = 'Online';
      }
      else {
        NetDiv.textContent = "Offline";
        NetDiv.className = 'Offline';
      }
    }

    updateNet();
    window.addEventListener('online', updateNet);
    window.addEventListener('offline', updateNet);


    const words = ["OPEN YOUTUBE ", "TAKE SCREENSHOT", "OPEN FOLDER ", "DATE AND TIME ", "PLAY SONGS "];
    let i = 0;
    let j = 0;
    let currentWord = '';
    let isDeleting = false;

    function type() {
      if (i < words.length) {
        if (!isDeleting && j <= words[i].length) {
          currentWord = words[i].substring(0, j++);
        }
        if (isDeleting && j >= 0) {
          currentWord = words[i].substring(0, j--);
        }
        document.getElementById("typing").textContent = currentWord;
        if (j == words[i].length) isDeleting = true;
        if (isDeleting && j === 0) {
          isDeleting = false;
          i++;
          if (i === words.length) i = 0;
        }
        setTimeout(type, isDeleting ? 200 :100);
      }
    }
    type();






const responcebox = document.getElementById("response");
function typeResponse(text, speed = 60){
  let index = 0;
  responcebox.innerHTML += "<br>";
  const typing = setInterval(() => {
    if(index <text.length){
      responcebox.innerHTML += text.charAt(index);
      responcebox.scrollTop = responcebox.scrollHeight;
      index++
    }else{
      clearInterval(typing);
    }
  }, speed);
}


