// Run with Node and @napi-rs/canvas from the story workspace.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert')
const {createCanvas,loadImage}=require(require.resolve('@napi-rs/canvas',{paths:[process.cwd()]}))
const [dir,out]=process.argv.slice(2)
const titles=['王著刺阿合马','耶律楚材救汴梁','哈剌哈孙定宫变','张养浩赈关中','郭守敬开通惠河']
let captions='',sources='',manifest=''
const sha=bytes=>crypto.createHash('sha256').update(bytes).digest('hex')
function save(name,data){fs.writeFileSync(path.join(out,name),data,{flag:'wx'});manifest+=sha(data)+'  '+name+'\n'}
;(async()=>{
 for(const [k,title] of titles.entries()){
 const file=title+'.html',s=fs.readFileSync(path.join(dir,file),'utf8')
 manifest+=sha(s)+'  '+file+'\n'
 const rows=[...s.matchAll(/<figcaption[^>]*>(.*?)<\/figcaption>/gs)].map(m=>m[1].replace(/<[^>]*>/g,''))
 const imgs=[...s.matchAll(/<img [^>]*?src="data:image\/png;base64,([^"]+)"/g)]
 assert.equal(rows.length,[24,16,20,24,20][k]);assert.equal(imgs.length,rows.length)
 const end=s.slice(s.lastIndexOf('</figure>')+9).split('<details')[0].replace(/<[^>]*>/g,'')
 const source=s.split('</summary>')[1].split('</details>')[0].replace(/<[^>]*>/g,'')
 const heading='## '+(k+1)+' '+title+'\n'
 captions+=heading+rows.join('\n')+'\n结尾：'+end+'\n\n'
 sources+=heading+source+'\n\n'
 const w=190,h=338,c=createCanvas(6*w,Math.ceil(rows.length/6)*h),g=c.getContext('2d')
 g.fillStyle='white';g.fillRect(0,0,c.width,c.height)
 for(const [i,m] of imgs.entries()){
 const x=i%6*w,y=Math.floor(i/6)*h
 g.drawImage(await loadImage(Buffer.from(m[1],'base64')),x,y,w-1,h-1)
 g.fillStyle='white';g.fillRect(x,y,25,20);g.fillStyle='black';g.font='16px Arial';g.fillText(String(i+1),x+2,y+16)
 }
 save((k+1)+'.jpg',c.toBuffer('image/jpeg',91))
 }
 assert(!captions.includes('原文七年')&&!captions.includes('原文壬辰'))
 save('reader.md',captions);save('sources.md',sources)
 fs.writeFileSync(path.join(out,'hashes.txt'),manifest,{flag:'wx'})
})()
