
let currentIndex = 0;

let audio = document.getElementById("popupAudio");
let progressBar = document.getElementById("progressBar");
let currentTime = document.getElementById("currentTime");
let duration = document.getElementById("duration");
let playBtn = document.getElementById("playBtn");


// OPEN PLAYER

function openPlayer(title, singer, image, audioSrc){

    currentIndex = songs.findIndex(song => song.audio === audioSrc);
    document.querySelectorAll(".card").forEach(card=>{
    card.classList.remove("active-song");
});

document.querySelectorAll(".card")[currentIndex].classList.add("active-song");

    document.getElementById("playerPopup").style.display = "flex";
    document.getElementById("popupTitle").innerText = title;
    document.getElementById("popupSinger").innerText = singer;
    document.getElementById("popupImage").src = image;

    audio.src = audioSrc;
    audio.load();

    audio.onloadedmetadata = function(){
        duration.innerText = formatTime(audio.duration);
    }

    audio.play();
    playBtn.innerText = "⏸";
}


// CLOSE PLAYER

function closePlayer(){

    document.getElementById("playerPopup").style.display="none";
    audio.pause();
    playBtn.innerText="▶";
}


// PLAY / PAUSE

function togglePlay(){

    if(audio.paused){

        audio.play();
        playBtn.innerText="⏸";

    }else{

        audio.pause();
        playBtn.innerText="▶";
    }

}


// NEXT SONG

function nextSong(){

    currentIndex++;

    if(currentIndex >= songs.length){
        currentIndex = 0;
    }

    let song = songs[currentIndex];

    openPlayer(song.title,song.singer,song.image,song.audio);

}


// PREVIOUS SONG

function prevSong(){

    currentIndex--;

    if(currentIndex < 0){
        currentIndex = songs.length-1;
    }

    let song = songs[currentIndex];

    openPlayer(song.title,song.singer,song.image,song.audio);

}


// AUTO NEXT

audio.addEventListener("ended", function(){

    nextSong();

});


// PROGRESS BAR

audio.addEventListener("timeupdate", function(){

    if(audio.duration){

        let progress = (audio.currentTime/audio.duration)*100;

        progressBar.value = progress;

        currentTime.innerText = formatTime(audio.currentTime);

        duration.innerText = formatTime(audio.duration);
    }

});


// SEEK

progressBar.addEventListener("input", function(){

    if(audio.duration){

        audio.currentTime = (progressBar.value/100)*audio.duration;

    }

});


// FORMAT TIME

function formatTime(time){

    if(isNaN(time)) return "0:00";

    let minutes = Math.floor(time/60);
    let seconds = Math.floor(time%60);

    if(seconds<10){
        seconds="0"+seconds;
    }

    return minutes+":"+seconds;
}
