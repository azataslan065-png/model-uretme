import{build}from'/root/app/node_modules/esbuild/lib/main.js';const S='/home/claude/model-uretme/kaynak/src/cag/';
for(const[a,b]of[['deneme.js','deneme.js'],['ana.js','cag.js']]){try{await build({entryPoints:[S+a],bundle:true,format:'esm',minify:a==='ana.js',outfile:'/root/tri/yayin/'+b,nodePaths:['/root/app/node_modules'],target:'es2022',legalComments:'none',logLevel:'error'})}catch(e){if(!/ana.js/.test(e.message)||a==='deneme.js')process.exitCode=1}}
import fs from'fs';fs.copyFileSync(S+'index.html','/root/tri/yayin/index.html');
