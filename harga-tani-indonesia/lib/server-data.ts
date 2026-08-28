import fs from 'node:fs'; import path from 'node:path'; import type {DataFile} from './data';
export function readData():DataFile{const p=path.join(process.cwd(),'public','data','prices.json'); try{return JSON.parse(fs.readFileSync(p,'utf8'))}catch{return {updatedAt:'',source:'Bank Indonesia PIHPS',rows:[]}}}
