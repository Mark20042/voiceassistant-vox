import React, { useRef } from 'react';
import { useFrame } from '@react-three/fiber';
import { Sphere, MeshDistortMaterial } from '@react-three/drei';

export function AICore({ status }) {
    const mesh = useRef();

    useFrame((state) => {
        if (!mesh.current) return;

        const t = state.clock.getElapsedTime();

        if (status === "Listening...") {
            mesh.current.rotation.x = Math.sin(t * 2);
            mesh.current.scale.setScalar(2.2 + Math.sin(t * 5) * 0.2);
        } else if (status === "Speaking...") {
            mesh.current.rotation.y += 0.05;
            mesh.current.scale.setScalar(2.5 + Math.sin(t * 10) * 0.1);
        } else if (status === "Processing...") {
            mesh.current.rotation.z += 0.02;
            mesh.current.rotation.x += 0.02;
            mesh.current.scale.setScalar(2.1 + Math.sin(t * 15) * 0.15); // Fast jitter for thinking
        } else {
            // Ready/Idle
            mesh.current.rotation.y += 0.008;
            mesh.current.rotation.z += 0.005;
            mesh.current.scale.setScalar(2 + Math.sin(t) * 0.05);
        }
    });

    const getMaterialProps = () => {
        switch (status) {
            case "Listening...":
                return {
                    color: "#a855f7", // Purple
                    distort: 0.6,
                    speed: 4,
                    emissive: "#7c3aed",
                    emissiveIntensity: 0.8
                };
            case "Speaking...":
                return {
                    color: "#ec4899", // Pink
                    distort: 0.4,
                    speed: 2,
                    emissive: "#db2777",
                    emissiveIntensity: 0.6
                };
            case "Processing...":
                return {
                    color: "#f59e0b", // Amber/Orange
                    distort: 0.8,
                    speed: 8,
                    emissive: "#d97706",
                    emissiveIntensity: 0.9
                };
            default: // Ready
                return {
                    color: "#8b5cf6", // Violet
                    distort: 0.3,
                    speed: 1.5,
                    emissive: "#6d28d9",
                    emissiveIntensity: 0.4
                };
        }
    };

    const props = getMaterialProps();

    return (
        <Sphere ref={mesh} visible args={[1, 64, 64]} scale={2}>
            <MeshDistortMaterial
                attach="material"
                roughness={0.2}
                metalness={0.8}
                {...props}
            />
        </Sphere>
    );
}
