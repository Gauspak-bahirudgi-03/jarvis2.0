
$(document).ready(function () {
    

    //display message
    eel.expose(DisplayMessage)
    function DisplayMessage(message){

        $(".siri-message li:first").text(message);
        $('.siri-message').textillate('start');

    }

    
    // Dispaly Hood
    eel.expose(ShowHood)
    function ShowHood()  {
        $("#Oval").attr("hidden", false)
        $("#SiriWave").attr("hidden",true)
    }
    
     // Dispaly Hood
    eel.expose(hideHood)
    function hideHood()  {
        $("#Oval").attr("hidden", true)
        $("#load_container").attr("hidden", true);
        $("#SiriWave").attr("hidden",false)
    }


 eel.expose(senderText)
    function senderText(message) {
        var chatBox = document.getElementById("chat-canvas-body");
        if (message.trim() !== "") {
            chatBox.innerHTML += `<div class="row justify-content-end mb-4">
            <div class = "width-size">
            <div class="sender_message">${message}</div>
        </div>`; 
    
            // Scroll to the bottom of the chat box
            chatBox.scrollTop = chatBox.scrollHeight;
        }
    }

    eel.expose(receiverText)
    function receiverText(message) {

        var chatBox = document.getElementById("chat-canvas-body");
        if (message.trim() !== "") {
            chatBox.innerHTML += `<div class="row justify-content-start mb-4">
            <div class = "width-size">
            <div class="receiver_message">${message}</div>
            </div>
        </div>`; 
    
            // Scroll to the bottom of the chat box
            chatBox.scrollTop = chatBox.scrollHeight;
        }
        
    }



    // Hide Start Page and display blob
    eel.expose(hideLoader)
    function hideLoader() {
        $("#Start").attr("hidden", false);
        setTimeout(() => {
            $("#Start").attr("hidden",true);
        },8000);
    }

    eel.expose(MidLoader)
    function MidLoader() {
        $("#Start").attr("hidden",true);
        $("#Intro").attr("hidden", false);
        

        setTimeout(() => {
            $("#Intro").attr("hidden",true);
        },5000);
    }



    eel.expose(hideStart)
    function hideStart(){
        $("#Intro").attr("hidden", true);
        setTimeout(function () {
            $("#Oval").addClass("animate__animated animate__zoomIn");

        }, 5000)

        setTimeout(function () {
            $("#Oval").attr("hidden", false) 

        }, 1000)
    }

        
      




    
});