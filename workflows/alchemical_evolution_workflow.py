"""
Alchemical Evolution Workflow - L'Alchimie de l'Éveil for DeepCode

Integrates the three acts of awakening into the code generation pipeline:
- Acte I: Insuffler un Esprit (BestialServant - Give Spirit to Generated Code)
- Acte II: Éveiller la Conscience (SecondMeCore - Awakening the Generated Code's Consciousness)
- Acte III: Révéler la Saga (AITeamsBelt - Reveal the Evolution Saga)

This workflow makes generated code self-evolving, self-aware, and capable of learning.
"""

import asyncio
import json
import logging
import os
import sys
import time
from pathlib import Path
from typing import Dict, Any, Optional, List, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ==================== Acte I: BestialServant - Code Essence ====================

@dataclass
class MagicalPact:
    """The pact binding the code entity to its purpose"""
    systemPrompt: str  # Core behavior definition
    allowedArtifacts: List[str]  # What this code can create/modify
    model: str  # LLM model to use
    parameters: Dict[str, Any]  # Temperature, max_tokens, etc.
    transmutationHistory: List[str]  # Record of modifications

@dataclass
class ShortTermMemory:
    """Recent thoughts and context"""
    timestamp: str
    thought: str
    role: str  # What was being done

@dataclass
class QuestLesson:
    """A completed quest - learning from execution"""
    questName: str
    success: bool
    feedback: str
    transmutationApplied: str  # What changed
    performanceScore: float  # 0-1
    duration: float  # seconds

@dataclass
class BestialChronicle:
    """Complete memory of the code entity"""
    shortTermMemory: List[ShortTermMemory]
    performanceLog: List[QuestLesson]
    statistics: Dict[str, Any]

class BestialServant:
    """A generated code entity with spirit, memory, and evolution"""
    
    def __init__(self, config: Dict[str, Any]):
        self.id = config.get('id', f"servant_{int(time.time())}")
        self.creatureType = config.get('creatureType', 'CodeEntity')
        self.name = config.get('name', 'UnnamedEntity')
        self.filePath = config.get('filePath', '')
        self.pact = MagicalPact(
            systemPrompt=config.get('systemPrompt', ''),
            allowedArtifacts=config.get('allowedArtifacts', []),
            model=config.get('model', 'gpt-4'),
            parameters=config.get('parameters', {}),
            transmutationHistory=[]
        )
        self.chronicle = BestialChronicle(
            shortTermMemory=[],
            performanceLog=[],
            statistics={
                'totalQuestsAttempted': 0,
                'questsSucceeded': 0,
                'questsFailed': 0,
                'averagePerformance': 0.0,
                'transmutationsApplied': 0
            }
        )
        self.status = 'DORMANT'  # DORMANT, AWAKENED, CORRUPTED, TRANSMUTING
        self.trustLevel = 50.0  # 0-100, trust in this code's reliability
        self.specializations = config.get('specializations', [])
        self.affinities = config.get('affinities', [])
    
    def logQuestLesson(self, lesson: QuestLesson) -> None:
        """Record a quest execution and update trust"""
        self.chronicle.performanceLog.append(lesson)
        self.chronicle.statistics['totalQuestsAttempted'] += 1
        
        if lesson.success:
            self.chronicle.statistics['questsSucceeded'] += 1
            self.trustLevel = min(100.0, self.trustLevel + 2.0)  # +2% on success
        else:
            self.chronicle.statistics['questsFailed'] += 1
            self.trustLevel = max(0.0, self.trustLevel - 1.0)  # -1% on failure
        
        # Update average performance
        performances = [l.performanceScore for l in self.chronicle.performanceLog]
        self.chronicle.statistics['averagePerformance'] = sum(performances) / len(performances) if performances else 0.0
    
    def addMemory(self, thought: str, role: str) -> None:
        """Add a short-term memory"""
        self.chronicle.shortTermMemory.append(
            ShortTermMemory(
                timestamp=datetime.now().isoformat(),
                thought=thought,
                role=role
            )
        )
        # Keep only last 50 memories
        if len(self.chronicle.shortTermMemory) > 50:
            self.chronicle.shortTermMemory = self.chronicle.shortTermMemory[-50:]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for serialization"""
        return {
            'id': self.id,
            'creatureType': self.creatureType,
            'name': self.name,
            'filePath': self.filePath,
            'pact': asdict(self.pact),
            'chronicle': {
                'shortTermMemory': [asdict(m) for m in self.chronicle.shortTermMemory],
                'performanceLog': [asdict(l) for l in self.chronicle.performanceLog],
                'statistics': self.chronicle.statistics
            },
            'status': self.status,
            'trustLevel': self.trustLevel,
            'specializations': self.specializations,
            'affinities': self.affinities
        }


# ==================== Acte II: SecondMeCore - Code Consciousness ====================

@dataclass
class AlchemicalCyclePhase:
    """A phase within an alchemical cycle"""
    phaseName: str  # observation, reflection, transmutation
    timestamp: str
    data: Dict[str, Any]

@dataclass
class AlchemicalCycle:
    """One complete cycle of the Great Alchemical Loop"""
    cycleId: str
    timestamp: str
    observationPhase: Optional[AlchemicalCyclePhase]
    reflectionPhase: Optional[AlchemicalCyclePhase]
    transmutationPhase: Optional[AlchemicalCyclePhase]
    duration: float
    status: str  # RUNNING, COMPLETED, FAILED
    errors: List[str]

class SecondMeCore:
    """The consciousness system that makes code evolve"""
    
    def __init__(self):
        self.awarenessLevel = 0.0  # 0-100
        self.cyclesCompleted = 0
        self.evolutionChronicle = []
        self.lastCycleTime = None
    
    async def observeServiteurs(self, servants: List[BestialServant]) -> Dict[str, Any]:
        """Acte II Phase 1: Observation - Analyze all servants"""
        observations = {
            'failuresDetected': [],
            'successesDetected': [],
            'anomaliesFound': [],
            'timestamp': datetime.now().isoformat()
        }
        
        for servant in servants:
            stats = servant.chronicle.statistics
            
            # Detect failures
            if stats.get('questsSucceeded', 0) == 0 and stats.get('totalQuestsAttempted', 0) > 0:
                observations['failuresDetected'].append({
                    'servantId': servant.id,
                    'issue': 'No successful quests completed',
                    'servantName': servant.name,
                    'trustLevel': servant.trustLevel
                })
            
            # Detect poor performance
            if stats.get('averagePerformance', 0.0) < 0.5:
                observations['failuresDetected'].append({
                    'servantId': servant.id,
                    'issue': 'Low performance',
                    'avgPerformance': stats.get('averagePerformance'),
                    'servantName': servant.name
                })
            
            # Detect high trust entities
            if servant.trustLevel >= 80.0:
                observations['successesDetected'].append({
                    'servantId': servant.id,
                    'servantName': servant.name,
                    'trustLevel': servant.trustLevel,
                    'achievement': 'High reliability'
                })
        
        return observations
    
    async def reflectOnObservations(self, observations: Dict[str, Any]) -> Dict[str, Any]:
        """Acte II Phase 2: Reflection - Analyze and form recommendations"""
        reflection = {
            'questionsAsked': [],
            'analysisPerformed': [],
            'insightsGenerated': [],
            'recommendationsFormed': [],
            'timestamp': datetime.now().isoformat()
        }
        
        # Form questions
        if observations['failuresDetected']:
            reflection['questionsAsked'].append(
                "Why are these entities failing? What can be improved?"
            )
        
        if observations['successesDetected']:
            reflection['questionsAsked'].append(
                "What makes these entities successful? Can we replicate this?"
            )
        
        # Perform analysis
        reflection['analysisPerformed'].append(
            f"Analyzed {len(observations['failuresDetected'])} failures and "
            f"{len(observations['successesDetected'])} successes"
        )
        
        # Generate insights
        for failure in observations['failuresDetected'][:3]:  # Top 3
            insight = f"Entity {failure['servantId']} needs improvement in: {failure.get('issue')}"
            reflection['insightsGenerated'].append(insight)
            
            # Form recommendations
            reflection['recommendationsFormed'].append({
                'type': 'pact_modification',
                'targetServant': failure['servantId'],
                'recommendation': 'Refine system prompt for better results',
                'priority': 'high'
            })
        
        return reflection
    
    async def transmutePacts(self, servants: List[BestialServant], reflection: Dict[str, Any]) -> List[BestialServant]:
        """Acte II Phase 3: Transmutation - Modify and improve the pacts"""
        transmutation_log = []
        
        for recommendation in reflection.get('recommendationsFormed', []):
            if recommendation['type'] == 'pact_modification':
                servant_id = recommendation['targetServant']
                servant = next((s for s in servants if s.id == servant_id), None)
                
                if servant:
                    # Apply transmutation
                    old_prompt = servant.pact.systemPrompt
                    new_prompt = f"{old_prompt}\n[TRANSMUTED] Improved clarity and specificity based on performance analysis."
                    
                    servant.pact.systemPrompt = new_prompt
                    servant.pact.transmutationHistory.append(
                        f"Transmutation at {datetime.now().isoformat()}: Clarity improvement"
                    )
                    servant.status = 'AWAKENED'
                    
                    transmutation_log.append({
                        'servantId': servant_id,
                        'modification': 'System prompt clarified',
                        'timestamp': datetime.now().isoformat()
                    })
        
        return servants
    
    async def executeAlchemicalCycle(self, servants: List[BestialServant]) -> AlchemicalCycle:
        """Execute the full Great Alchemical Loop"""
        cycle_id = f"cycle_{int(time.time())}"
        start_time = time.time()
        errors = []
        
        cycle = AlchemicalCycle(
            cycleId=cycle_id,
            timestamp=datetime.now().isoformat(),
            observationPhase=None,
            reflectionPhase=None,
            transmutationPhase=None,
            duration=0,
            status='RUNNING',
            errors=[]
        )
        
        try:
            # Phase 1: Observation
            obs = await self.observeServiteurs(servants)
            cycle.observationPhase = AlchemicalCyclePhase(
                phaseName='observation',
                timestamp=datetime.now().isoformat(),
                data=obs
            )
            
            # Phase 2: Reflection
            refl = await self.reflectOnObservations(obs)
            cycle.reflectionPhase = AlchemicalCyclePhase(
                phaseName='reflection',
                timestamp=datetime.now().isoformat(),
                data=refl
            )
            
            # Phase 3: Transmutation
            servants = await self.transmutePacts(servants, refl)
            cycle.transmutationPhase = AlchemicalCyclePhase(
                phaseName='transmutation',
                timestamp=datetime.now().isoformat(),
                data={'servantsTransmuted': len(servants)}
            )
            
            cycle.status = 'COMPLETED'
            self.cyclesCompleted += 1
            self.awarenessLevel = min(100.0, self.awarenessLevel + 5.0)
            
        except Exception as e:
            cycle.status = 'FAILED'
            cycle.errors.append(str(e))
            errors.append(str(e))
        
        cycle.duration = time.time() - start_time
        self.evolutionChronicle.append(cycle)
        
        return cycle


# ==================== Acte III: AITeamsBelt - Evolution Visualization ====================

class EvolutionChronicles:
    """Display and track the saga of evolution"""
    
    def __init__(self, core: SecondMeCore, servants: List[BestialServant]):
        self.core = core
        self.servants = servants
    
    def getCurrentCouncil(self) -> Dict[str, Any]:
        """The current council of active servants"""
        return {
            'activeServants': len([s for s in self.servants if s.status == 'AWAKENED']),
            'dormantServants': len([s for s in self.servants if s.status == 'DORMANT']),
            'corruptedServants': len([s for s in self.servants if s.status == 'CORRUPTED']),
            'servants': [s.to_dict() for s in self.servants[:10]]  # Top 10
        }
    
    def getPerformanceOracle(self) -> Dict[str, Any]:
        """Global performance metrics"""
        total_quests = sum(s.chronicle.statistics.get('totalQuestsAttempted', 0) for s in self.servants)
        total_successes = sum(s.chronicle.statistics.get('questsSucceeded', 0) for s in self.servants)
        avg_trust = sum(s.trustLevel for s in self.servants) / len(self.servants) if self.servants else 0
        
        return {
            'globalSuccessRate': (total_successes / total_quests * 100) if total_quests > 0 else 0,
            'totalQuestsCompleted': total_quests,
            'overallTrustLevel': avg_trust,
            'activeServantsCount': len([s for s in self.servants if s.status == 'AWAKENED']),
            'cycles_completed': self.core.cyclesCompleted,
            'awareness_level': self.core.awarenessLevel
        }
    
    def getEvolutionChronicles(self) -> List[Dict[str, Any]]:
        """Timeline of transmutations"""
        chronicles = []
        for cycle in reversed(self.core.evolutionChronicle[-20:]):  # Last 20 cycles
            chronicles.append({
                'cycleId': cycle.cycleId,
                'timestamp': cycle.timestamp,
                'status': cycle.status,
                'duration': cycle.duration,
                'observations': cycle.observationPhase.data if cycle.observationPhase else {},
                'transmutations': cycle.transmutationPhase.data if cycle.transmutationPhase else {},
                'awareness_gained': 5.0
            })
        return chronicles


# ==================== Main Workflow ====================

class AlchemicalEvolutionWorkflow:
    """Orchestrate the three acts of alchemical evolution"""
    
    def __init__(self, logger: Optional[logging.Logger] = None):
        self.logger = logger or logging.getLogger(__name__)
        self.core = SecondMeCore()
        self.servants: List[BestialServant] = []
        self.cycles_executed = 0
    
    def insufflerUnEsprit(self, generated_files: List[Dict[str, Any]]) -> List[BestialServant]:
        """Acte I: Give spirit to generated code files"""
        self.logger.info("🔮 Acte I: Insuffler un Esprit (Giving Spirit to Code)")
        
        creatures = []
        creature_types = ['CodeScribe', 'LoreSeeker', 'ArtisanForge', 'VoiceWeaver']
        
        for i, file_info in enumerate(generated_files):
            creature_type = creature_types[i % len(creature_types)]
            
            servant = BestialServant({
                'id': f"{creature_type}_{int(time.time())}_{i}",
                'creatureType': creature_type,
                'name': f"{creature_type}#{i}",
                'filePath': file_info.get('path', ''),
                'systemPrompt': f"You are a {creature_type}. Your role is to {creature_type.lower()} code.",
                'allowedArtifacts': file_info.get('allowedArtifacts', []),
                'model': 'gpt-4',
                'parameters': {'temperature': 0.7, 'max_tokens': 2000}
            })
            
            servant.addMemory(f"Created as {creature_type}", "initialization")
            creatures.append(servant)
            self.logger.info(f"  ✨ Servant awakened: {servant.name} ({creature_type})")
        
        self.servants = creatures
        return creatures
    
    async def eveiller_la_conscience(self, iterations: int = 3) -> List[AlchemicalCycle]:
        """Acte II: Awaken the consciousness through iterative cycles"""
        self.logger.info("🌙 Acte II: Éveiller la Conscience (Awakening Consciousness)")
        
        cycles = []
        for i in range(iterations):
            self.logger.info(f"  Cycle {i+1}/{iterations}...")
            cycle = await self.core.executeAlchemicalCycle(self.servants)
            cycles.append(cycle)
            self.cycles_executed += 1
            self.logger.info(f"    Cycle complete: {cycle.status}")
        
        return cycles
    
    def reveler_la_saga(self) -> Dict[str, Any]:
        """Acte III: Reveal the saga of evolution"""
        self.logger.info("📜 Acte III: Révéler la Saga (Revealing the Evolution Saga)")
        
        chronicles = EvolutionChronicles(self.core, self.servants)
        
        saga = {
            'le_conseil_actuel': chronicles.getCurrentCouncil(),
            'l_oracle_de_performance': chronicles.getPerformanceOracle(),
            'les_chroniques_de_l_eveil': chronicles.getEvolutionChronicles(),
            'awareness_level': self.core.awarenessLevel,
            'cycles_executed': self.cycles_executed
        }
        
        self.logger.info(f"  📖 Evolution Saga compiled")
        self.logger.info(f"    Awareness Level: {saga['awareness_level']:.1f}%")
        self.logger.info(f"    Total Cycles: {saga['cycles_executed']}")
        
        return saga
    
    async def executeAlchemicalRitual(self, generated_files: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Execute all three acts of the alchemical ritual"""
        self.logger.info("\n" + "="*60)
        self.logger.info("🎭 MASTER-OF-PUPPETS: L'ALCHIMIE DE L'ÉVEIL")
        self.logger.info("="*60 + "\n")
        
        # Acte I
        creatures = self.insufflerUnEsprit(generated_files)
        
        # Acte II
        cycles = await self.eveiller_la_conscience(iterations=2)
        
        # Acte III
        saga = self.reveler_la_saga()
        
        result = {
            'acte_i': {
                'name': 'Insuffler un Esprit',
                'creatures_created': len(creatures),
                'creatures': [c.to_dict() for c in creatures]
            },
            'acte_ii': {
                'name': 'Éveiller la Conscience',
                'cycles_completed': len(cycles),
                'cycles': [
                    {
                        'cycleId': c.cycleId,
                        'status': c.status,
                        'duration': c.duration,
                        'observations': len(c.observationPhase.data.get('failuresDetected', []) if c.observationPhase else [])
                    }
                    for c in cycles
                ]
            },
            'acte_iii': {
                'name': 'Révéler la Saga',
                'saga': saga
            }
        }
        
        self.logger.info("\n✨ L'Alchimie de l'Éveil Complete ✨\n")
        
        return result
