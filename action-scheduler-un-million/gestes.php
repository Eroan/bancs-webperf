<?php /* wp eval-file gestes.php <état> <passages> : gestes d'Action Scheduler chronométrés */
[ $e, $n ] = $args; $st = ActionScheduler::store(); global $wpdb; add_action( 'banc_utile', '__return_null' );
$G = array( 'as_next_scheduled_action, tâche absente' => fn() => as_next_scheduled_action( 'banc_absent' ), 'as_has_scheduled_action, tâche présente' => fn() => as_has_scheduled_action( 'banc_periodique' ), 'as_next_scheduled_action, nom à un million de lignes terminées' => fn() => as_next_scheduled_action( 'banc_termine' ),
	'planifier une action' => fn() => as_enqueue_async_action( 'banc_utile' ), 'réserver un lot de 25' => null, 'compter les actions par état' => fn() => $st->action_counts() );
if ( ! as_next_scheduled_action( 'banc_periodique' ) ) as_schedule_recurring_action( time() + 86400, 3600, 'banc_periodique' );
for ( $i = -1; $i < (int) $n; $i++ ) foreach ( $G as $k => $f ) { if ( null === $f ) { $f = fn() => $st->stake_claim( 25 ); } $t = hrtime( true ); $r = $f(); $ms = ( hrtime( true ) - $t ) / 1e6;
	if ( $r instanceof ActionScheduler_ActionClaim ) { $v = count( $r->get_actions() ); $st->release_claim( $r ); } else $v = is_array( $r ) ? count( $r ) : (int) (bool) $r; if ( $i >= 0 ) printf( "%s\t%s\t%.3f\t%d\n", $e, $k, $ms, $v ); }
$wpdb->query( "DELETE FROM {$wpdb->prefix}actionscheduler_actions WHERE hook = 'banc_utile'" );
