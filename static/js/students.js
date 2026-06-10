const searchInput =
document.getElementById(
"searchInput"
);

if(searchInput){

searchInput.addEventListener(
"keyup",
function(){

const filter =
this.value.toLowerCase();

const rows =
document.querySelectorAll(
"#studentTable tr"
);

rows.forEach(
function(row,index){

if(index === 0){
return;
}

const text =
row.innerText.toLowerCase();

if(
text.includes(filter)
){

row.style.display = "";

}
else{

row.style.display = "none";

}

});

});

}