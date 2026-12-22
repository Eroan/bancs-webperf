// Code publié dans la fiche du wiki : page ouverte dans l'éditeur, à coller dans la console
const cible = { headline: 'text', button: 'text', container: 'element', grid: 'element', image: 'media' };
const S = wp.data.select( 'core/block-editor' ), D = wp.data.dispatch( 'core/block-editor' ), vus = new Set(), refus = [];
const vers = ( b ) => { const [ e, n ] = b.name.split( '/' ); return e === 'generateblocks' && cible[ n ] ? 'generateblocks/' + cible[ n ] : null; };
const suivant = ( l ) => { for ( const b of l ) { const i = suivant( b.innerBlocks ); if ( i ) return i; if ( vers( b ) && ! vus.has( b.clientId ) ) return b; } };
for ( let b; ( b = suivant( S.getBlocks() ) ); ) {
	vus.add( b.clientId );
	const permis = wp.blocks.getPossibleBlockTransformations( [ b ] ).some( ( t ) => t.name === vers( b ) );
	const n = permis && wp.blocks.switchToBlockType( b, vers( b ) );
	if ( n ) D.replaceBlocks( b.clientId, n ); else refus.push( b.name + ' ' + b.attributes.uniqueId );
	await new Promise( ( r ) => setTimeout( r, 800 ) );   // le temps que le CSS du nouveau bloc soit compilé
}
console.log( 'refusés au moins une fois :', refus );
