import { Component } from '@angular/core';
import { BlocTimer } from './bloc-timer';
import { BlocIdle } from './bloc-idle';
import { BlocInteraction } from './bloc-interaction';
import { BlocHover } from './bloc-hover';
@Component({
  selector: 'app-root',
  imports: [BlocTimer, BlocIdle, BlocInteraction, BlocHover],
  template: `<h1>banc-defer</h1>
    @defer (on timer(1500ms)) { <bloc-timer /> } @placeholder { <p id="p-timer">attente timer</p> }
    @defer (on idle) { <bloc-idle /> } @placeholder { <p id="p-idle">attente idle</p> }
    @defer (on interaction) { <bloc-interaction /> } @placeholder { <button id="p-interaction">attente interaction</button> }
    @defer (on hover) { <bloc-hover /> } @placeholder { <p id="p-hover">attente hover</p> }`,
})
export class App {}
