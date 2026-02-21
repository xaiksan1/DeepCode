"""
DeepCode Enhanced with Alchemical Evolution

This module wraps the standard code implementation workflow with the 
three acts of alchemical evolution, making generated code self-aware 
and continuously evolving.

The integration works as follows:
1. Standard DeepCode workflow generates code files
2. Alchemical Evolution workflow (Acte I-III) awakens the generated code
3. Code becomes self-monitoring and self-improving through cycles
4. Evolution saga is tracked and displayed
"""

import asyncio
import json
import logging
import os
import sys
from pathlib import Path
from typing import Dict, Any, Optional, List

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from workflows.code_implementation_workflow import CodeImplementationWorkflow
from workflows.alchemical_evolution_workflow import AlchemicalEvolutionWorkflow


class DeepCodeWithAlchemy:
    """
    Enhanced DeepCode workflow with Alchemical Evolution capability.
    
    This workflow combines:
    - DeepCode's powerful code generation from papers
    - Alchemical Evolution's self-awareness and continuous improvement
    
    Result: Generated code that evolves and improves over time
    """
    
    def __init__(self, config_path: str = "mcp_agent.secrets.yaml"):
        self.logger = self._create_logger()
        self.deepcode_workflow = CodeImplementationWorkflow(config_path)
        self.alchemy_workflow = AlchemicalEvolutionWorkflow(self.logger)
        self.evolution_enabled = True
    
    def _create_logger(self) -> logging.Logger:
        """Create logger for workflow"""
        logger = logging.getLogger(__name__)
        logger.setLevel(logging.INFO)
        if not logger.handlers:
            handler = logging.StreamHandler()
            handler.setFormatter(
                logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
            )
            logger.addHandler(handler)
        return logger
    
    async def runEnhancedWorkflow(
        self,
        plan_file_path: str,
        target_directory: Optional[str] = None,
        enable_alchemical_evolution: bool = True,
        evolution_iterations: int = 3
    ) -> Dict[str, Any]:
        """
        Run the complete enhanced workflow:
        1. Generate code using DeepCode
        2. Apply alchemical evolution to make it self-aware
        3. Return combined results
        """
        
        self.logger.info("\n" + "="*70)
        self.logger.info("🧙 DEEPCODE WITH ALCHEMICAL EVOLUTION")
        self.logger.info("="*70 + "\n")
        
        # Phase 1: Standard DeepCode workflow
        self.logger.info("📝 Phase 1: Code Generation with DeepCode")
        self.logger.info("-" * 70)
        
        try:
            code_result = await self.deepcode_workflow.run_workflow(
                plan_file_path=plan_file_path,
                target_directory=target_directory,
                pure_code_mode=False,
                enable_read_tools=True
            )
            self.logger.info("✅ Code generation complete")
        except Exception as e:
            self.logger.error(f"❌ Code generation failed: {e}")
            raise
        
        # Phase 2: Alchemical Evolution (if enabled)
        if enable_alchemical_evolution:
            self.logger.info("\n🔮 Phase 2: Alchemical Evolution")
            self.logger.info("-" * 70)
            
            # Extract generated files information
            generated_files = self._extractGeneratedFiles(code_result, target_directory)
            
            # Execute the three acts
            try:
                alchemy_result = await self.alchemy_workflow.executeAlchemicalRitual(
                    generated_files
                )
                self.logger.info("✅ Alchemical evolution complete")
            except Exception as e:
                self.logger.error(f"❌ Alchemical evolution failed: {e}")
                alchemy_result = {"error": str(e)}
        else:
            alchemy_result = None
        
        # Phase 3: Combine results
        self.logger.info("\n📊 Phase 3: Results Integration")
        self.logger.info("-" * 70)
        
        combined_result = {
            'deepcode_phase': code_result,
            'alchemy_phase': alchemy_result,
            'workflow_status': 'COMPLETE',
            'timestamp': __import__('datetime').datetime.now().isoformat()
        }
        
        # Save combined results
        self._saveEnhancedResults(combined_result, target_directory)
        
        self.logger.info("\n" + "="*70)
        self.logger.info("🎉 WORKFLOW COMPLETE - Code is now Self-Aware and Evolving!")
        self.logger.info("="*70 + "\n")
        
        return combined_result
    
    def _extractGeneratedFiles(self, code_result: Dict[str, Any], target_directory: Optional[str]) -> List[Dict[str, Any]]:
        """Extract information about generated files from code result"""
        generated_files = []
        
        # Look for generate_code directory
        if target_directory:
            code_dir = Path(target_directory) / "generate_code"
            if code_dir.exists():
                for py_file in code_dir.glob("*.py"):
                    generated_files.append({
                        'path': str(py_file),
                        'name': py_file.stem,
                        'type': 'python',
                        'allowedArtifacts': ['modify_self', 'create_tests', 'log_performance']
                    })
        
        # Also check for files in result metadata
        if 'generated_files' in code_result:
            for file_info in code_result['generated_files']:
                if file_info not in generated_files:
                    generated_files.append(file_info)
        
        # Ensure we have at least placeholder files
        if not generated_files:
            generated_files = [
                {
                    'path': 'generated_code.py',
                    'name': 'generated_code',
                    'type': 'python',
                    'allowedArtifacts': ['modify_self', 'create_tests', 'log_performance']
                }
            ]
        
        self.logger.info(f"📂 Identified {len(generated_files)} generated files for evolution")
        return generated_files
    
    def _saveEnhancedResults(self, result: Dict[str, Any], target_directory: Optional[str]) -> None:
        """Save the combined results to a JSON file"""
        
        if target_directory:
            output_file = Path(target_directory) / "alchemy_evolution_result.json"
        else:
            output_file = Path("alchemy_evolution_result.json")
        
        try:
            # Serialize the result (handle non-serializable objects)
            serializable_result = json.loads(
                json.dumps(result, default=str)
            )
            
            with open(output_file, 'w') as f:
                json.dump(serializable_result, f, indent=2)
            
            self.logger.info(f"💾 Results saved to: {output_file}")
        except Exception as e:
            self.logger.warning(f"⚠️  Could not save results: {e}")


# ==================== Convenience Functions ====================

async def runDeepCodeWithAlchemy(
    plan_file_path: str,
    target_directory: Optional[str] = None,
    enable_evolution: bool = True
) -> Dict[str, Any]:
    """
    Convenience function to run enhanced workflow
    
    Usage:
        result = await runDeepCodeWithAlchemy(
            plan_file_path="path/to/plan.md",
            target_directory="output",
            enable_evolution=True
        )
    """
    workflow = DeepCodeWithAlchemy()
    return await workflow.runEnhancedWorkflow(
        plan_file_path=plan_file_path,
        target_directory=target_directory,
        enable_alchemical_evolution=enable_evolution
    )


if __name__ == "__main__":
    # Example usage
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python deepcode_with_alchemy.py <plan_file> [target_directory]")
        sys.exit(1)
    
    plan_file = sys.argv[1]
    target_dir = sys.argv[2] if len(sys.argv) > 2 else None
    
    asyncio.run(
        runDeepCodeWithAlchemy(
            plan_file_path=plan_file,
            target_directory=target_dir,
            enable_evolution=True
        )
    )
