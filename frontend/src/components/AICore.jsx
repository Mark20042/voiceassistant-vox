import React, { useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import { Sphere, MeshDistortMaterial } from '@react-three/drei';

export function AICore({ isListening, isSpeaking }) {
    const mesh = useRef();

    useFrame((state) => {
        if (!mesh.current) return;

        const t = state.clock.getElapsedTime();

        if (isListening) {
            mesh.current.rotation.x = Math.sin(t * 2);
            mesh.current.scale.setScalar(2.2 + Math.sin(t * 5) * 0.2);
        } else if (isSpeaking) {
            mesh.current.rotation.y += 0.05;
            mesh.current.scale.setScalar(2.5 + Math.sin(t * 10) * 0.1);
        } else {
            mesh.current.rotation.y += 0.008;
            mesh.current.rotation.z += 0.005;
            mesh.current.scale.setScalar(2 + Math.sin(t) * 0.05);
        }
    });

    return (
        <Sphere ref={mesh} visible args={[1, 64, 64]} scale={2}>
            <MeshDistortMaterial
                color={isListening ? "#a855f7" : isSpeaking ? "#ec4899" : "#8b5cf6"}
                attach="material"
                distort={isListening ? 0.6 : 0.4}
                speed={isListening ? 4 : 1.5}
                roughness={0.2}
                metalness={0.8}
                emissive={isListening ? "#7c3aed" : isSpeaking ? "#db2777" : "#6d28d9"}
                emissiveIntensity={isListening ? 0.8 : 0.4}
            />
        </Sphere>
    );
}
