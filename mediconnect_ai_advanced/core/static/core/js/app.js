document.addEventListener("DOMContentLoaded",()=>{
 const form=document.getElementById("chat-form"); if(!form)return;
 const input=document.getElementById("chat-message"), log=document.getElementById("chat-log"), lang=document.getElementById("language");
 function add(text,who){const el=document.createElement("div");el.className="bubble "+who;el.textContent=text;log.appendChild(el);log.scrollTop=log.scrollHeight;}
 async function send(text){if(!text.trim())return;add(text,"user");input.value="";const body=new URLSearchParams({message:text,language:lang.value});try{const r=await fetch(window.CHAT_API,{method:"POST",headers:{"X-CSRFToken":getCookie("csrftoken"),"Content-Type":"application/x-www-form-urlencoded"},body});const data=await r.json();add(data.reply,"bot");}catch(e){add("Sorry, the assistant is temporarily unavailable.","bot");}}
 form.addEventListener("submit",e=>{e.preventDefault();send(input.value);});
 document.querySelectorAll("[data-prompt]").forEach(b=>b.addEventListener("click",()=>send(b.dataset.prompt)));
 const voice=document.getElementById("voice-btn");voice?.addEventListener("click",()=>{const SR=window.SpeechRecognition||window.webkitSpeechRecognition;if(!SR){add("Voice input is not supported in this browser. Try Chrome or type your message.","bot");return;}const rec=new SR();rec.lang=lang.value==="Arabic"?"ar-AE":"en-US";rec.onresult=e=>{input.value=e.results[0][0].transcript;send(input.value);};rec.onerror=()=>add("Could not hear that. Please try again or type your message.","bot");rec.start();});
});
function getCookie(name){let v=null;if(document.cookie){for(const c of document.cookie.split(";")){const t=c.trim();if(t.startsWith(name+"=")){v=decodeURIComponent(t.substring(name.length+1));break;}}}return v;}
