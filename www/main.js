$(document).ready(function () {
    
    eel.init()()
    
    $('.text').textillate({
        loop:true,
        sync: true,
        in:{
            effect:"bounceIn"
        }, 
        out:{
            effect:"bounceOut"
        }, 
    });

     $('.text1').textillate({
        autoStart : true,
        in :{
            effect : 'fadeIn', 
            delayscale : 0.1, 
            delay : 50, 
            sync : false, 
            shuffle : false
        }
        
        
    });



    $("#MicBtn").click(function () { 
        eel.hotsound()

       eel.takecommand()
       eel.allCommands()() 
    });

    $("#SendBtn").click(function () { 
        eel.clicksound()
    });
    $("#ChatBtn").click(function () { 
       eel.hotsound()
    });
    
    $("#closeBtn").click(function () { 
       eel.hotsound()
    });
    $("#SettingsBtn").click(function () { 
       eel.hotsound()
    });


    function doc_keyUp(e) {
        // this would test for whichever key is 40 (down arrow) and the ctrl key at the same time

        if (e.key === 'j' && e.metaKey) {
            eel.hotsound()
            $("#Oval").attr("hidden", true);
            $("#SiriWave").attr("hidden", false);
            eel.allCommands()()
        }
    }
    document.addEventListener('keyup', doc_keyUp, false);

    document.addEventListener("keyup", function (e){
        if (e.key === "Enter"){
            let message = $("#chatbox").val();
            PlayAssistant(message);
        }
    });
   
// to play assisatnt 
    function PlayAssistant(message) {

        if (message != "") {

            $("#Oval").attr("hidden", true);
            $("#load_container").attr("hidden", false);
            eel.allCommands(message);
            $("#chatbox").val("")
            $("#MicBtn").attr('hidden', false);
            $("#SendBtn").attr('hidden', true);

        }

    }
    // toogle fucntion to hide and display mic and send button 
    function ShowHideButton(message) {
        if (message.length == 0) {
            $("#MicBtn").attr('hidden', false);
            $("#SendBtn").attr('hidden', true);
        }
        else {
            $("#MicBtn").attr('hidden', true);
            $("#SendBtn").attr('hidden', false);
        }
    }

    $("#chatbox").keyup(function () { 

        let message = $("#chatbox").val();
        ShowHideButton(message)

    });

    $("#SendBtn").click(function () {

        let message = $("#chatbox").val();
        PlayAssistant(message)
        
    });   

});
